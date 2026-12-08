# 2026-12-08 KNZ_03 詳細反省（自動・実購入なし）

- 公式着順：2-5-1-6-7（上位3頭 [2, 5, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 3220／損益 2520／PFS 460.0%
- 参照：{"revision": "KNZ_03.r2", "ticket_sha256": "1904c0a2b8520d38a4ca262dfb85f023ec0f8fc2391076253099cf5f010cbfc5", "frozen_at": "2026-12-08T15:03:38.273424+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 370／損益 -5630／PFS 6.2%
- 参照：{"final_receipt_sha256": "b8bafb489f50696d05798d90a1f14f490ba48a53cd50e76fe1dc181c5d1ea29e", "result_receipt_sha256": "11f27133583d9b6e43bc68d352de9c1f7217fc9434d5844911719a18b870b315", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "65a334987c372aa1ef2340f774108421ab35820fbd2b3e7178e54f936041b3eb", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 4510, "pfs": 50.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T06:08:44.753897+00:00", "source_receipt_sha256": "71200a62cd45bdcfe74dabf290b57b03327afbe25373d76d7027e0c64809917c", "signed_final_at": "2026-12-08T06:08:51.754239+00:00", "delivered_ticket_sha256": "ad241fce1a88eaf23d356e19082b0e53066eea4004454f87cd58ca41f655d719", "settled_ticket_sha256": "b8bafb489f50696d05798d90a1f14f490ba48a53cd50e76fe1dc181c5d1ea29e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.079} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 6.2, "profit_loss": -5630, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 6.2, "tickets": 60, "payout": 370} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bd89208b1fbefea3`／Learning State `3439c6a5ea2f`</sub>
