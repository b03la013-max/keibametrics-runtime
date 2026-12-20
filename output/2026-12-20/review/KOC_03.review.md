# 2026-12-20 KOC_03 詳細反省（自動・実購入なし）

- 公式着順：6-5-7-12-8（上位3頭 [6, 5, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 400／損益 -300／PFS 57.1%
- 参照：{"revision": "KOC_03.r2", "ticket_sha256": "f03be5e46e6676510559ee1188d65d12bb89558aa51f638bf9bf30bde9faed4b", "frozen_at": "2026-12-20T15:57:40.035514+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 13130／損益 7130／PFS 218.8%
- 参照：{"final_receipt_sha256": "f5387ac6a2950481d3821c3080651ff794dbb322998ba946a627b0def094dc00", "result_receipt_sha256": "475f157f7a3defebd0e4525ae1194004035d4ea118b7a49cbdcd57322e1a3649", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9d91c272bdbf2fbd7ce6bde029b62a861c1fb1c65d26a3771e58f705278caebd", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 13130, "pfs": 84.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T07:27:08.261244+00:00", "source_receipt_sha256": "dbc507fab1ee771e5146abf2b7d392bd9c1060eed1ebae3a97b1fde23cdbb56a", "signed_final_at": "2026-12-20T07:27:23.862616+00:00", "delivered_ticket_sha256": "a801a0fb942f152c4b70fe95341dd857716c210cac6d30b855b4f6ea22466bfd", "settled_ticket_sha256": "f5387ac6a2950481d3821c3080651ff794dbb322998ba946a627b0def094dc00"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ベンテンカグラ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 218.8, "profit_loss": 7130, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3daa5e277f0f5d38`／Learning State `06e8c30d241f`</sub>
