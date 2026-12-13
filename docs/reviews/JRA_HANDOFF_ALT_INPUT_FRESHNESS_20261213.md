# 引き継ぎ：代替経路（区分 C）の入力の鮮度（状態 OPEN）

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
