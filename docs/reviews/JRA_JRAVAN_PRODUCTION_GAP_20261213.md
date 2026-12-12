# 中央版 本番（完全フル規格）が JRA-VAN で動かない理由と復旧の道筋（2026-12-13 0時）

ChatGPT 再指令（2026-12-12 23:48「JRA-VANによる中央版正式予測本体の復旧」）第2条への回答。JRA-VAN の生データは含まない。

## 1. 止まっている場所（コード）
- 当日の自動運転 `runtime/jra_source_runtime/jra_race_day_autopilot.py` → 日程の解決 `jra_race_day_resolver.py`（JRA 公式カレンダー）が 403 → 「0レース」で終了。
- 本番の SOURCE は Railway の取得ランタイム（`runtime/jra_source_runtime/`）が www.jra.go.jp のページを取り、生のページの sha256 つきで署名した封筒（envelope）。その中身を `prepare_production_numerical`（SOURCE→features→Base→Full20）が読む。jra.go.jp に直接依存している取得部品：
  | 部品 | 取るもの | JRA-VAN の代わり |
  |---|---|---|
  | jra_race_card_detail.py | 出馬表（全馬の枠・馬番・騎手・斤量・取消除外）＋各馬の近4走（日付・場・着順・頭数・人気・斤量・距離・芝ダ・タイム・馬場・馬体重・上がり3F・着差・通過順・騎手） | RA/SE（当日）＋過去の RA/SE（蓄積 RACE のセットアップ） |
  | jra_horse_history.py | 各馬の全成績ページ | 過去の SE（蓄積 RACE）・競走馬マスタ UM |
  | jra_person_stats.py | 騎手・調教師の成績ページ | 騎手マスタ KS・調教師マスタ CH（本年・累計の成績を含む）／過去 SE からの集計 |
  | jra_pedigree_harvest.py 等 | 血統 | 繁殖馬マスタ HN・産駒マスタ SK・系統情報 BT（BLOD）／UM の3代血統 |
  | jra_official_pdf.py | 取消・除外の確定（PDF） | 0B16 の AV（出走取消・競走除外） |
  | jra_official_daily.py | 馬場（クッション値・含水率・お知らせ） | 0B16 の WE（天候・馬場状態）。クッション値・含水率は JRA-VAN の提供範囲を要確認（無ければ UNKNOWN） |
  | jra_market_observation.py | オッズ・人気・馬体重（T-55/T-12） | 0B31（単複）・0B32〜（馬連等）・0B11（馬体重） |
  | jra_same_day_results.py / jra_results_backfill.py | 結果・払戻 | 0B12（SE 確定・HR 払戻） |
  | 調教 | （公式には無く競馬ブック等） | 坂路 HC（SLOP）・ウッド WC（WOOD） |

## 2. 区別（混同しない）
- データ取得不能：なし（上の項目は JRA-VAN の提供範囲。クッション値・含水率だけ要確認）。
- アダプタ未実装：上の全部。JRA-VAN の値を本番 SOURCE と同じ形（`detail.runners[].recent_runs` 等）に変換する部品が無い。← 本当の原因。
- Evidence 不足：過去走・馬歴・人物成績は、蓄積 RACE を取り込めば揃う（取り込み中）。
- 正式権限：本番 SOURCE は「JRA 公式ページの生データ＋署名」が前提。JRA-VAN を本番の取得元にするのは情報源の切替で、事前登録の基準に合格してから（Owner の自動採用規則、ChatGPT 追加条件）。それまでは影（Shadow）。
- 実行環境：JRA-VAN の取得は自宅 Windows だけ（1台・1度に1作業）。

## 3. 今夜やったこと
- 蓄積 RACE（2024-01-01 以降の過去の出馬表・成績）のセットアップ取得を自宅 Windows で開始（07:45 で止めて開催日の取得を空ける。続きは次回）。保存先は Windows の SQLite のみ（private `tools/jravan_setup.py`）。
- 12/13 の配信は「代替予想＋JRA-VAN」＝診断区分 C と表示を訂正（完全フル規格の B と呼ばない）。

## 4. 次（順番）
1. 蓄積の取り込み結果（件数・期間・所要時間）を確認。
2. 変換部品（アダプタ）：12/13 の出走馬について、過去 RACE から近4走・全成績を `detail` と同じ形で作る（Windows 上で計算し、レース単位の入力だけ private へ）。
3. 結果既知のレース（12/12）1つで、テンプレートの封筒に差し替えて prepare_production_numerical → 引き継ぎ（AKI 含む）→ MEC を通す技術試験（技術検証のみ。成績に数えない）。Rev2 再計算（`runtime/analysis/jra_rev2_recompute.py`）と同じやり方。
4. 通れば 12/13 の未発走レースで影（Shadow）として発走前に凍結・記録。KRS（外部）・署名つき FINAL への接続は、その後。
5. 事前登録の基準（取得成功率・全指数の実計算率・発走前完成率など）を決めて本番切替を判定。
