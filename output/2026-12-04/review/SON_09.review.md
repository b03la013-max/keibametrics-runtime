# 2026-12-04 SON_09 詳細反省（自動・実購入なし）

- 公式着順：2-9-4-8-5（上位3頭 [2, 9, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 0／払戻 940／損益 140／PFS 117.5%
- 参照：{"revision": "SON_09.r2", "ticket_sha256": "19a9c25589669c4d1170e3ecd931280a548ff17d60a8d2f8a83b2799e88db518", "frozen_at": "2026-12-04T14:00:10.684842+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 7550／損益 1550／PFS 125.8%
- 参照：{"final_receipt_sha256": "9463dbec14bb18b1357460cfdb05016cf23b755b5cef907555b2729b0e67c916", "result_receipt_sha256": "332912f5d79f6dc99d48c3c1eceb106c7bcb92186744e35eb69f4c9a45683314", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f020f327a59a1f0f3d9d3f91da96631c708967d2847efa6678232c17b65174c9", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 7550, "pfs": 62.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-04T05:04:42.236828+00:00", "source_receipt_sha256": "a018f3a6dce98816e5703cbc1bb82c127c5dc1c3d1866a149b9262977115031c", "signed_final_at": "2026-12-04T05:04:54.782632+00:00", "delivered_ticket_sha256": "78c8c902b7aec3056ac2e83bd6156b3fa5da367c64a41e82dc526b6c6e52f69d", "settled_ticket_sha256": "9463dbec14bb18b1357460cfdb05016cf23b755b5cef907555b2729b0e67c916"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 9, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 125.8, "profit_loss": 1550, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f5bcce87ae444af1`／Learning State `2f3fafd72618`</sub>
