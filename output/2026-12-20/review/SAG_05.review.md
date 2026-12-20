# 2026-12-20 SAG_05 詳細反省（自動・実購入なし）

- 公式着順：8-12-4-7-6（上位3頭 [8, 12, 4]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 5／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_05.r2", "ticket_sha256": "9a900ff3898ebb822aaa1dfe24e1088d5ef06e8735d2058fb442c80f4eb2061c", "frozen_at": "2026-12-20T16:49:28.181296+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6760／損益 760／PFS 112.7%
- 参照：{"final_receipt_sha256": "fb4d571fd696d0d688ffe8f567daa48aaf7cc76a88360818bc5d13c7af5d8633", "result_receipt_sha256": "295287ec8a4457929bec0a1d8313589cbfc3d4bf42103a4067eb179013431e78", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "88e0d9473852b3c5cf64fc8332969c99ab798af97bce7637fe92030d348f4330", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 6760, "pfs": 43.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T08:22:03.463474+00:00", "source_receipt_sha256": "9c650cbbe8820614d539c3a9b454645267d2560ff3c8e720ec499f03cf72aefa", "signed_final_at": "2026-12-20T08:22:19.361644+00:00", "delivered_ticket_sha256": "725ce1b434894220177262041bde9d2abda827dc398bfd53d7f42257265d59a2", "settled_ticket_sha256": "fb4d571fd696d0d688ffe8f567daa48aaf7cc76a88360818bc5d13c7af5d8633"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 9, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 12, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 112.7, "profit_loss": 760, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7eddf9bab0cb6d64`／Learning State `747dbf14e8b2`</sub>
