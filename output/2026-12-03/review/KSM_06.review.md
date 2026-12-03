# 2026-12-03 KSM_06 詳細反省（自動・実購入なし）

- 公式着順：1-2-5-3-7（上位3頭 [1, 2, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1120／損益 420／PFS 160.0%
- 参照：{"revision": "KSM_06.r2", "ticket_sha256": "5e5a0540a24b711126752818fab45701d00795c6b7c6d09dd247d7a5de19f2c9", "frozen_at": "2026-12-03T12:15:08.938966+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 9370／損益 3370／PFS 156.2%
- 参照：{"final_receipt_sha256": "9beb38c344a54f944a2cbd765e00f447c5f8b85236d06b49df902a2ed3816451", "result_receipt_sha256": "492aa1cd0f63d0e7ece8062bf62d848c0cc8727fced26d9b500f3475cb5b4449", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b0f5c496b4c921fd388f2e53a5959a6e2bb872d720ad95d7cc50c5209174329a", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 9370, "pfs": 71.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T03:50:18.738854+00:00", "source_receipt_sha256": "a5565c12e6adb218bee447f59aa649c803e2c53cf99d340bb85a194252e53145", "signed_final_at": "2026-12-03T03:50:31.083752+00:00", "delivered_ticket_sha256": "8792ddff27827abcf4a8d1f11af09f9512e30518981cbb1d244d865b4c786db1", "settled_ticket_sha256": "9beb38c344a54f944a2cbd765e00f447c5f8b85236d06b49df902a2ed3816451"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 2, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 156.2, "profit_loss": 3370, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b1fbe3fd2449be3d`／Learning State `78fbdcdff548`</sub>
