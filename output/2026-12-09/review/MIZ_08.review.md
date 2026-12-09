# 2026-12-09 MIZ_08 詳細反省（自動・実購入なし）

- 公式着順：5-3-9-7-12（上位3頭 [5, 3, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 6／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1430／損益 730／PFS 204.3%
- 参照：{"revision": "MIZ_08.r2", "ticket_sha256": "0c2e3a79deedb59c8a499f5f19d26e1e27369bc88f22243ac30be3c4e5c7d2ea", "frozen_at": "2026-12-09T13:52:08.263068+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 18850／損益 12850／PFS 314.2%
- 参照：{"final_receipt_sha256": "6ae65c6564f44cb6673ef121c3d6941783044f84159e51e52c921720ea01b618", "result_receipt_sha256": "44a7eca0a722630207574fa0b32c0aa85f33ca80e4b705ac19f8d7b97bfddb9d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6636237962afcc35d8651748559f7c69fa0e4084815c92516b5e140eaa993f1a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 18850, "pfs": 130.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T04:52:53.720533+00:00", "source_receipt_sha256": "38b535bd1518cd1855b7f1e6560df432c7b5ea86af31d332c301c8e55b4634b9", "signed_final_at": "2026-12-09T04:53:06.533222+00:00", "delivered_ticket_sha256": "24c4ff332ce194da7a4544c651c661819d3bea33698dd8465d926f253e90aa82", "settled_ticket_sha256": "6ae65c6564f44cb6673ef121c3d6941783044f84159e51e52c921720ea01b618"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [2]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 3, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 314.2, "profit_loss": 12850, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `61454c638e4192a9`／Learning State `eb56212352b5`</sub>
