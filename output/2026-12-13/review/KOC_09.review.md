# 2026-12-13 KOC_09 詳細反省（自動・実購入なし）

- 公式着順：8-2-10-7-6（上位3頭 [8, 2, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 4200／損益 2600／PFS 262.5%
- 参照：{"revision": "KOC_09.r2", "ticket_sha256": "36b31f4650f94197ca0e65994a118504eebf856cdbdb2ed4784210472e37bc65", "frozen_at": "2026-12-13T18:40:45.176047+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 3200／損益 200／PFS 106.7%
- 参照：{"final_receipt_sha256": "14f9cb7c2375d1119de9a91220648f592438e356c87a5cb57317c5632d9a0b3d", "result_receipt_sha256": "e023fb7e1b6f8e5961cd128a5eabb8270bb3d18000887d0e7c05821e30f33e68", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0f5739fbe9ead39f4d4ab1224f370caccc2944793cd621528eb3c1c9b6fc30b2", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 3200, "pfs": 22.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T09:47:32.381567+00:00", "source_receipt_sha256": "fad1bfca4049f275a7d6cacf2fb16f212e315ea0524551088ef7261cf32c8942", "signed_final_at": "2026-12-13T09:47:44.843547+00:00", "delivered_ticket_sha256": "19b683d5c209f9d796f330e445edc106d10daa287508ad85e58fb9f446f5f403", "settled_ticket_sha256": "14f9cb7c2375d1119de9a91220648f592438e356c87a5cb57317c5632d9a0b3d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 2, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 106.7, "profit_loss": 200, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `acb4c27b1be3d8a6`／Learning State `dc888c0a97fa`</sub>
