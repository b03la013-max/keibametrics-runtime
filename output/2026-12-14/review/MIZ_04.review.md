# 2026-12-14 MIZ_04 詳細反省（自動・実購入なし）

- 公式着順：8-7-3-4-2（上位3頭 [8, 7, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 4560／損益 2960／PFS 285.0%
- 参照：{"revision": "MIZ_04.r2", "ticket_sha256": "17ceea8bf82527227537fd26b5cbdbd0fa5d1e11180963e0afc5fcbb41d3c152", "frozen_at": "2026-12-14T11:32:22.208964+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 260／損益 -2740／PFS 8.7%
- 参照：{"final_receipt_sha256": "4470ee9ac61119c9d774d84daf1f121727742357d973b20cd9c48bba7fc6fda8", "result_receipt_sha256": "4d90863de358944c39f679671372ea6d2ff2db06e84bef963f12749a3774e8c2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b44137ea6324ecaa9563860e87180ed7f26a48c8011cfd466123ae98bf0c74db", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 4560, "pfs": 31.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T02:35:41.290141+00:00", "source_receipt_sha256": "76829691dd4bcb8443c0e74dce1d5ffb8c3e3cde5a9d433054603c52ab747761", "signed_final_at": "2026-12-14T02:35:54.199466+00:00", "delivered_ticket_sha256": "006136c35c969b6762c8486e973c92519146581da819891eeb51a917db7e1184", "settled_ticket_sha256": "4470ee9ac61119c9d774d84daf1f121727742357d973b20cd9c48bba7fc6fda8"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（キタスピエル）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 7, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 8.7, "profit_loss": -2740, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 8.7, "tickets": 30, "payout": 260} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ffe219f4f0ec707d`／Learning State `b94d4527e89c`</sub>
