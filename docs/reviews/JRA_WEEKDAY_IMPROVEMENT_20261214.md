# 中央版 平日の改善 2026-12-14（月）

対象の開催：D1 = 2026-12-12（土）、D2 = 2026-12-13（日）。どちらも JRA 公式 403 で本番 FINAL 0件、予想は区分 C（代替経路）。
次の開催：2026-12-19（土）。マージ期限：12-18（金）21:00。
読んだもの：`docs/reviews/JRA_HANDOFF_*.md`（OPEN 5件・IN_PROGRESS 1件）、`runtime/jra_race_reviews/2026-12-1{2,3}/`（各36R・_day_summary）、
`runtime/jra_race_reviews/ledger.json`（660行）、`runtime/jra_governance/2026-12-1{2,3,4}.json`、`docs/reviews/JRA_WEEKDAY_IMPROVEMENT_20261209.md`、
private の `jra/review/chatgpt/20261213_36R_reflection_chatgpt.txt`（司令部13）、`jra/2026-12-1{2,3}/` の精算、事前登録 `KM_JRA_FORWARD_OOS_PREREG_20261219_*`（DRIVE26〜30）。

## 0. 引き継ぎ

| ファイル | 状態 | 内容 |
|---|---|---|
| JRA_HANDOFF_ZAIW_C6F0_REBASE_20261207.md | **DONE**（今回） | c6f0732ede を ZAI_WIN v1.2 相手に比べ直す記録を実装（下記） |
| JRA_HANDOFF_NEP_20261208.md | IN_PROGRESS（据え置き） | D・E(D) は次回以降 |
| JRA_HANDOFF_NON_OFFICIAL_SOURCE_20261212.md | OPEN | 6（12/12 の結果の代替取得）を JRA-VAN 確定成績で解消・精算（下記 §2）。1〜5 は JRA-VAN SOURCE の引き継ぎと重なるため据え置き |
| JRA_HANDOFF_JRAVAN_SOURCE_20261212.md | OPEN | 別のセッションが進行中（#684〜#715、事前登録 `KM_JRA_PREREG_20261213_JRAVAN_SOURCE_PRODUCTION.json`）。このタスクでは触らない |
| JRA_HANDOFF_ALT_INPUT_FRESHNESS_20261213.md | OPEN | 1 は #695 で追加済み。2 は private の alt_predict.py の次の日付の版で行う（12/19 の版はまだ無い）。次回 |
| JRA_HANDOFF_BVI_LAB3_DAMLINE_20261211.md | OPEN | 次回以降（別のセッションが BVI の蓄積 DB 母集団の事前調査を private で実行中） |

1回に1件の規則で ZAIW を選んだ理由：12/09 の週報で「次回」と決めていたもので、最も古い OPEN。評価のみで本番に触れず、12/19 から結果前の凍結を自動で始められる。

### ZAIW_C6F0_REBASE の結果（記録のみ、本番不変）

- 実装：`runtime/analysis/jra_zaiw_rebase_v12.py`（freeze / evaluate / summary）→ `runtime/jra_zaiw_rebase_v12/<race_id>/`・`summary.json`。
  研究ワークフロー `km-jra-index-research.yml` に組み込み、12/19 以降は FINAL ごとに結果前に凍結する。テスト `tests/test_jra_zaiw_rebase_v12.py`。
- 比較：同じ凍結済み FINAL の base_final_values で、c6f0732ede（11/14 登録の weights_by_surface、変更なし）と ZAI_WIN v1.2 の順位。
  式と入力は発走前に固定。11/30〜12/06 の 71R は計算だけが結果後（`computed_after_result=true` と明記）。
  本番の zai_win と v1.2 の再計算は 71R 全部で一致（PRODUCTION_IS_V1_2）。

| 範囲 | R | 上位3頭の平均順位の差（候補 − v1.2） | 95% 区間 | 勝ち馬3位内率の差 | 判定 |
|---|---|---|---|---|---|
| primary：v1.2 本番（11/30〜12/06） | 71 | +0.005 | [−0.023, +0.038] | 0.0 pt | CONTINUE（100R 未満・区間上限 ≥ 0） |
| 参考：v1.1 時代（11/15〜11/29） | 127 | +0.016 | [−0.005, +0.037] | 0.0 pt | 参考（採否に使わない） |

- 芝 35R +0.010、ダ 36R 0.000。順位が変わったのは 198R 中 69R。
- 読み：v1.1 相手に出ていた −0.195 は、同じ型の重み直し（S3）の v1.2 にすでに取り込まれており、c6f0732ede の上乗せは見えない。
  事前登録の条件・係数は変えず、100R に達したら verdict を KIEP が読む（棄却は 30R 以上で区間下限 > 0）。12/12・12/13 は本番 FINAL が無く数に入らない。

## 1. 集計

### P0（12/12・12/13、件数）

| 種類 | 12/12 | 12/13 | 状況 |
|---|---|---|---|
| P0_OFFICIAL_403（公式の自動取得拒否） | 36 | 36 | 外部要因。JRA-VAN SOURCE の引き継ぎで別のセッションが対応中 |
| P0_NO_PRODUCTION_FINAL / NO_PREDICTION_BEFORE_OWNER_INSTRUCTION | 6 | 36 | 同上（12/13 は R56 適格 Shadow 4R が精算まで到達） |
| P0_RESULT_UNAVAILABLE（精算不能） | 36 | 0 | **今回解消**（JRA-VAN 確定成績で精算、PFS 47.79%）。§2 |
| P0_C_TSL_STALE_CHECKOUT | — | 16 | #695 で鮮度チェックを追加済み。代替予想の手順への組み込みは ALT_INPUT_FRESHNESS の 2・3 |
| P0_C_BLOODB_MISSING | — | 1 | 単発。繰り返しなし |

### 繰り返している弱点（11月以降の台帳、競馬場×芝ダ×距離帯、12/13 に出たもので計3回以上）

C 経路の種類名（C_WIN_RANK7P など）は本番の名前にそろえて数えた。

| 帯 | 弱点 | 回数（開催日数） | 内訳 |
|---|---|---|---|
| 中京・ダ・短距離 | WIN_RANK7P（勝ち馬が7位以下） | 3（3日） | 12/05 R3（Static 13位・8人気）、12/06 R6（8位・2人気）、12/13 R6（C 10位・7人気）、すべて1勝クラス |
| 中山・ダ・マイル | HIT_BUT_LOSS（的中しても赤字） | 3（2日） | 12/05 R10（230円/1,500円）、12/13 R3（1,820円/2,700円）、R10（1,090円/2,700円）、いずれも1番人気か2番人気の勝ち |
| 中山・芝・短距離 | WIN_RANK4_6 | 3（2日） | 12/06 R5・R11、12/13 R2 |

12/13 全体（区分 C 36R、PFS 74.91%）：HIT_BUT_LOSS 13、THIRD_OUT_P3 11、WIN_RANK4_6 9、SECOND_OUT_P2 8、WIN_RANK7P 4。
最初の失敗は W の役割 13R が最多。場別 PFS は阪神 103.5%・中京 65.0%・中山 56.0%（司令部13 の集計と一致）。

## 2. 直した P0

- 新しいコードの修正はなし（本番の式・重み・券面規則を変えない運用の修正に該当するものは、12/13 の反省 #695・#698 で直されていた）。
- 12/12 の精算不能（**解消**）：JRA-VAN の蓄積 DB の書き出しには払戻（HR）が無かったため、private の jravan-results（20261212）を起動
  （1回目は同じ取得係の concurrency 群の別ジョブに置き換えられて取消、21:43 の2回目が成功、36R 取得）。
  private `jra/2026-12-12/alt_predictions/settlement.json` の batch 指定どおりの発走前券面だけを、`tools/jravan_settle.py` の精算関数で精算
  → private `jra/2026-12-12/settlement/settlement.json`（手順 `settlement/run1212.py`）。券面は結果後に変えていない。
  **区分 C 30R：実効投資 79,100円（返還 1,900円を除く）・払戻 37,800円・PFS 47.79%・的中 14R・黒字 7R。**
  司令部13 の参考精算（Drive の公式結果の転記、`settlement_ref_drive_kanbu13.json`）と全30R の払戻が一致。
  12/12 の race_reviews（勝ち馬の順位分類）は確定済みの記録を書き換えず、次の開催日の反省で追記する。

## 3. 新しい候補

なし。

### 見送った理由

- 中京・ダ・短距離 WIN_RANK7P（3R）：勝ち馬の人気が 8・2・7 とばらばらで、共通の原因がデータで見えない。場別 15R の基準に対して登録前の件数が 3R。
  W を広げる既存の候補（DRIVE26・DRIVE28、12/19 から記録）と重なる。
- 中山・ダ・マイル HIT_BUT_LOSS（3R）：上位人気の勝ちで配当が券の点数に届かない型。低配当構造で点数を半分にする DRIVE29（12/19 から記録）と重複。
- 中山・芝・短距離 WIN_RANK4_6（3R）：W 幅の既存候補と重複、件数不足。
- 既存案の係数・条件は変えていない。終わった・棄却の候補：今回なし（c6f0732ede は v1.2 相手で CONTINUE）。

## 4. 次の開催までに残っていること

- PR #722 のマージ（期限 12-18 21:00）。マージ後、12/19 の FINAL から研究ワークフローが c6f0732ede 対 v1.2 の結果前の凍結を始める。
- 12/12 の race_reviews への勝ち馬順位の追記（精算は済み）。
- 次回：ALT_INPUT_FRESHNESS の 2（12/19 の alt_predict.py の版）、NEP の D・E(D)、BVI_LAB3。
