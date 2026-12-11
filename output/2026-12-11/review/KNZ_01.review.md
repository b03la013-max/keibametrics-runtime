# 2026-12-11 KNZ_01 詳細反省（自動・実購入なし）

- 公式着順：6-3-7-4-2（上位3頭 [6, 3, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 5／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 120／損益 -580／PFS 17.1%
- 参照：{"revision": "KNZ_01.r2", "ticket_sha256": "57d564731945a86d0d73a090464a7e2d406f970780f0cccb74422801e28c2b8f", "frozen_at": "2026-12-11T13:55:25.694059+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 5340／損益 2340／PFS 178.0%
- 参照：{"final_receipt_sha256": "aa116727e1b1ee4d919a947fa795b778eb19882b1689e410e5ca5489bbc5d6db", "result_receipt_sha256": "b62271116d38076bb32c7e2d8ba555e9a91721be35a7d5d3198571788097ac52", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e07b3d62ebe29d9c8e4a83c794acd3beeea1fb51b62f051bdc9b13aa875a17b3", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 5340, "pfs": 50.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T04:57:33.098285+00:00", "source_receipt_sha256": "de92850b530807b7b4f7a1bdae99d777cca26f32af044836b2eced2b0043f279", "signed_final_at": "2026-12-11T04:57:44.502256+00:00", "delivered_ticket_sha256": "5a9402cf91937c9b80e168bad74122864751e9d7a2fbb13e7594770f76b081a2", "settled_ticket_sha256": "aa116727e1b1ee4d919a947fa795b778eb19882b1689e410e5ca5489bbc5d6db"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ヴィオラダンサー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 3, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 178.0, "profit_loss": 2340, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b977573309a585b1`／Learning State `ff2cb5433a8e`</sub>
