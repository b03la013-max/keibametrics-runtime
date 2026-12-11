# 2026-12-11 NGY_06 詳細反省（自動・実購入なし）

- 公式着順：9-7-11-3-5（上位3頭 [9, 7, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 8／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_06.r2", "ticket_sha256": "d5ff0ab4e34ef3b3200fafb0521b1ca84e8363c922bea5a79e39cc7e73233c54", "frozen_at": "2026-12-11T14:21:21.440577+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 6560／損益 3560／PFS 218.7%
- 参照：{"final_receipt_sha256": "48459346af4ae5b7bdc42d9bc190d8fbd624017900519f745ccc89319a1c39a7", "result_receipt_sha256": "c1a6fc3370b6fb68a524e4dd344f78ab54c0fb3f9859f2589de405c6aecb7fd5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e6be2727c9a313ddeae3ea733cd8c0f83a5b4989c5aa4f4542b7358c7d4010c4", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 6560, "pfs": 42.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T05:22:53.140677+00:00", "source_receipt_sha256": "13e30890970761c0c57e4f8b594c83aaffd053f302fbb9cd137c658e00c16b13", "signed_final_at": "2026-12-11T05:23:05.816476+00:00", "delivered_ticket_sha256": "00029cf5828ab64a5944d2a29b24c64aa5c1ebb8ff7b1f17ca41e62fb81f3e39", "settled_ticket_sha256": "48459346af4ae5b7bdc42d9bc190d8fbd624017900519f745ccc89319a1c39a7"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 7, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 218.7, "profit_loss": 3560, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c28e333aed9db244`／Learning State `a5d97e425ab4`</sub>
