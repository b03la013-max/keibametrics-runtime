# 2026-12-16 KAW_01 詳細反省（自動・実購入なし）

- 公式着順：5-8-7-11-6（上位3頭 [5, 8, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 7／2着 8／3着 5；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_01.r2", "ticket_sha256": "21fd86756532a60ba6d443be5fdf8772e8d7760c0e2bc8134db9a4f020600d27", "frozen_at": "2026-12-16T14:12:23.797794+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 4890／損益 1890／PFS 163.0%
- 参照：{"final_receipt_sha256": "3bc303d12e3f58039dac38d2727479756547192673249dc5aeba7f50f4f429c0", "result_receipt_sha256": "45218af0c6fd22e24ca38baded874220bcf9e6004fec5a7359ef409c8d3f786e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bc3aa048260c3f3d9c134502a4d59a711097778c4f682bcc9b6ab0e238bff253", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 80390, "pfs": 515.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T05:14:36.996851+00:00", "source_receipt_sha256": "0df2f7d73cafad98ea78a2a1636b02ed890af275feefad6cf454b9a44ba3b3ac", "signed_final_at": "2026-12-16T05:14:50.980627+00:00", "delivered_ticket_sha256": "0160bf41edbfb8080ae3465eb4081b8fe4608f0ac5240c2571aba0bddae9f5ff", "settled_ticket_sha256": "3bc303d12e3f58039dac38d2727479756547192673249dc5aeba7f50f4f429c0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 8, 7], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 163.0, "profit_loss": 1890, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `611b658eb973b856`／Learning State `c9900c8d0663`</sub>
