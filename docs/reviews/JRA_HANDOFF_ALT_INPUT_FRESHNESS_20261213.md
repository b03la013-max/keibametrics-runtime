# 引き継ぎ：代替経路（区分 C）の入力の鮮度（状態 DONE：2026-12-16 平日の改善実装、PR #__PR__。1 は #695、2 は表示の部品 `provenance()`・`provenance_label()`・`stamp` を `runtime/analysis/jra_alt_input_freshness.py` に追加、3 は下の「代替予想を作るときの手順」。事前登録なし〔運用の修正で式・重み・券面は不変〕。週報 `docs/reviews/JRA_WEEKDAY_IMPROVEMENT_20261216.md`）

起票：2026-12-13 開催日の反省（定期実行、LEVEL-1 自己監査）。担当：中央版 週末の全レース反省→改善の実装（月・水）、および開催日の代替予想を作るセッション。

## 事実
- 12/13 の代替予想 36R のうち 16R（12:26・13:36・14:36 の便）で、送信時点の origin/main のパック
  （runtime/jra_supplemental_packs/<race_id>.json）には TSL- が入っていたのに、券面の情報源表示は TSL×。
  代替予想（private jra/<D>/alt_predictions/alt_predict.py）は手元の runtime の checkout のパックを読むため、pull していなかったと推定（git 履歴の照合。原因の断定はしない）。
- TSL は 09:01 に全36R 公開（private tsl_polls.jsonl）、パックへの反映は 12:10 から。
- 影響：tsl 成分（重み 0.10）が全馬 0。結果を見た後の再計算はしない（参考値も判断に使わない）。

## やること
1. 代替予想を作る前に `python3 runtime/analysis/jra_alt_input_freshness.py check <D>` を実行し、終了コード 2 なら `git pull` してから作る（このPRで追加）。
2. alt_predict.py の次の日付の版で、券面の情報源表示を「パックの読み込み時刻と main の commit」付きにする（式・重み・券面は変えない）。
3. 12/19（土）以降も JRA 公式 403 が続く場合、代替予想のセッションの手順に 1 を入れる。

## 代替予想を作るときの手順（2026-12-16 追記。12/19 以降、JRA 公式 403 が続き区分 C の代替予想を作る日に適用）
12/19 の alt_predict.py はまだ無い（private `jra/2026-12-19/` は未作成）。前の日付の版を写して作るときに、次の2か所だけ足す。式・重み・券面は変えない。
1. 作る前：`python3 runtime/analysis/jra_alt_input_freshness.py check <D>`。終了コード 2 なら `git -C <runtime> pull` してから作る（便ごとに毎回）。
2. alt_predict.py の版：
   - 先頭で `sys.path.insert(0, str(RT)); from runtime.analysis.jra_alt_input_freshness import provenance, provenance_label`
   - `score()` で `pack_feats(rid)` の直後に `pv = provenance(RT, rid)` を取り、返り値の dict に `pv=pv` を足す。
   - `render()` の2行目（`区分 C（…）　情報源 …`）の末尾に `f"　{provenance_label(s['pv'])}"` を足す。出力 JSON の各レースにも `pack_provenance=s['pv']` を残す。
   - 表示の例：`パック 12:26 読込・runtime 1a2b3c4d5e（main 一致）`／古いとき `（main より古い：TSL 欠け）`。古いと出たら送らずに pull して作り直す。
3. 1レースだけ確かめるとき：`python3 runtime/analysis/jra_alt_input_freshness.py stamp KM-JRA-<場>-<YYYYMMDD>-R<nn>`（終了コード 2＝main より古い）。
