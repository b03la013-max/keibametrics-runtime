# 中央版 平日の改善 2026-12-16（水）

対象の開催：D1 = 2026-12-12（土）、D2 = 2026-12-13（日）（12/14 の週報以降、新しい開催なし）。
次の開催：2026-12-19（土）。マージ期限：12-18（金）21:00。
読んだもの：`docs/reviews/JRA_HANDOFF_*.md`（OPEN 4件・IN_PROGRESS 1件・DONE 2件）、`docs/reviews/JRA_WEEKDAY_IMPROVEMENT_20261214.md`、
`runtime/jra_race_reviews/2026-12-1{2,3}/_day_summary.json`、`runtime/jra_governance/2026-12-1{5,6}.json`（対象レース 0・P0 0）、
private `jra/2026-12-13/alt_predictions/alt_predict.py`・`jra/review/chatgpt/`（12/13 以降の新しい反省なし）、
事前登録 `KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE26〜39`、KIEP-JRA 12/16 週次（#745：新規 0R、採用・戻し・新規登録なし）。

## 0. 引き継ぎ

| ファイル | 状態 | 内容 |
|---|---|---|
| JRA_HANDOFF_ALT_INPUT_FRESHNESS_20261213.md | **DONE**（今回、PR #__PR__） | 2：券面の情報源表示に「パックの読み込み時刻と commit」を付ける部品を実装。3：代替予想を作る日の手順を引き継ぎに追記 |
| JRA_HANDOFF_NEP_20261208.md | IN_PROGRESS（据え置き） | D・E(D) は次回以降（12/12・12/13 は本番 FINAL 0 件で、NEP の記録も前向きの母数が増えていない） |
| JRA_HANDOFF_NON_OFFICIAL_SOURCE_20261212.md | IN_PROGRESS（据え置き） | 1〜4 は JRA-VAN SOURCE の引き継ぎと重なる |
| JRA_HANDOFF_JRAVAN_SOURCE_20261212.md | OPEN | 別のセッションが進行中。このタスクでは触らない |
| JRA_HANDOFF_BVI_LAB3_DAMLINE_20261211.md | OPEN | 次回以降 |

1回に1件の規則で ALT_INPUT_FRESHNESS を選んだ理由：12/14 の週報で「次回」とした最初の項目で、12/19 も JRA 公式 403 が続けば
その日の代替予想に直接効く（12/13 は 36R 中 16R が TSL 成分 0 で出た）。

### ALT_INPUT_FRESHNESS の実装（運用の修正、本番の式・重み・券面は不変）

- `runtime/analysis/jra_alt_input_freshness.py` に追加：
  - `provenance(rt, race_id)`：パックの読み込み時刻（JST）、手元の HEAD、origin/main の commit、そのパックを最後に変えた commit、
    手元と main のパックの情報源の差（`missing_vs_ref`）、未コミットの変更の有無。fetch はしない（`check` で済ませる）。
  - `provenance_label(pv)`：券面の情報源表示に足す1句。例「パック 12:26 読込・runtime 1a2b3c4d5e（main 一致）」、
    古いとき「（main より古い：TSL 欠け）」、パックが無いとき「（パックなし）」。
  - CLI `stamp <race_id>`（終了コード 2＝main より古い）。
- テスト `tests/test_jra_alt_input_freshness.py`：新鮮・古い（TSL 欠け）・pull 後・パックなしの4型（計4件通過）。
- 12/19 の alt_predict.py はまだ無い（private `jra/2026-12-19/` 未作成）。代替予想を作るセッションが前の版を写すときに足す2か所
  （import と render の情報源の行）を引き継ぎに書いた。private の日付フォルダは開催日のセッションの持ち物なので、ここでは先に作らない。

## 1. 集計

12/14 の週報から新しい開催は無く、P0 と繰り返しの弱点の一覧は同じ（12/14 の週報 §1）。要点だけ再掲：

| 種類 | 12/12 | 12/13 | 状況 |
|---|---|---|---|
| P0_OFFICIAL_403 | 36 | 36 | 外部要因。JRA-VAN SOURCE の引き継ぎで別のセッションが対応中 |
| P0_NO_PRODUCTION_FINAL | 6 | 36 | 同上 |
| P0_RESULT_UNAVAILABLE | 36 | 0 | 12/14 に JRA-VAN 確定成績で精算済み（区分 C 30R、PFS 47.79%） |
| P0_C_TSL_STALE_CHECKOUT | — | 16 | #695 の check に加え、今回 `stamp`・券面表示の部品を追加（§0） |

| 帯 | 弱点 | 回数（開催日数） | 扱い |
|---|---|---|---|
| 中京・ダ・短距離 | WIN_RANK7P | 3（3日） | 既存 DRIVE26・DRIVE28 と重なる。場別 15R に対し件数不足 |
| 中山・ダ・マイル | HIT_BUT_LOSS | 3（2日） | 既存 DRIVE29 と重複 |
| 中山・芝・短距離 | WIN_RANK4_6 | 3（2日） | W 幅の既存候補と重複、件数不足 |

KAG（`runtime/jra_governance/2026-12-15.json`・`2026-12-16.json`）：対象レース 0、Red 指摘 0、P0 0。

## 2. 直した P0

- 新しい P0 なし（12/14 以降に開催が無く、governance の P0 も 0）。
- 12/13 の P0_C_TSL_STALE_CHECKOUT の再発防止を、引き継ぎの 2・3 として完了（§0、PR #__PR__）。

## 3. 新しい候補

なし。

### 見送った理由

- 繰り返している弱点の上位3件は、いずれも 12/19 から記録が始まる既存の候補（DRIVE26・28・29）と重なり、件数も場別 15R に届かない。
  同じものを別名で作らない規則に従い、新しい事前登録はしない。
- 既存案の係数・条件は変えていない。終わった・棄却の候補：今回なし。

## 4. 次の開催までに残っていること

- PR #__PR__ のマージ（期限 12-18 21:00、今回の実行でマージ済みの予定）。
- 12/19 に区分 C の代替予想を作る場合：`check` → 必要なら pull → alt_predict.py の版に provenance の2か所を足す（引き継ぎの手順）。
- 12/12 の race_reviews への勝ち馬順位の追記（12/14 から持ち越し、開催日の反省の担当）。
- 次回（12/21 月）：NEP の D・E(D)、BVI_LAB3。
