# 2026-12-13 SAG_09 詳細反省（自動・実購入なし）

- 公式着順：1-8-2-3-9（上位3頭 [1, 8, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 6／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_09.r2", "ticket_sha256": "5e3fa2ba9dd603ea0ab5b5a837de5883fd01b87e8ad5f3b9151e9d760d1b12a4", "frozen_at": "2026-12-13T19:06:47.812894+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 3360／損益 360／PFS 112.0%
- 参照：{"final_receipt_sha256": "95a571a5f3a38aabde7b026bd8a89204cf86ae0f032731e87df4344d8f37dc77", "result_receipt_sha256": "40f0ca0d0aed3ad2dff2eb0d0e63ec50d3e1766654cfab69492fd3144089646b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f0092b008239a8f2453aa96ec6349d29a6ebe339bd0020e2a7d7c47601c10d7a", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3360, "pfs": 25.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T10:14:48.751221+00:00", "source_receipt_sha256": "956b9421dbfc18cd5c04036b1bcad82b6251abc4d466ba1faac0a1f0168e72a2", "signed_final_at": "2026-12-13T10:14:58.377054+00:00", "delivered_ticket_sha256": "aed9244bcb534d77740b5c716e0e4ae4a40824df3b51bf5cf07b6e4029641e4d", "settled_ticket_sha256": "95a571a5f3a38aabde7b026bd8a89204cf86ae0f032731e87df4344d8f37dc77"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 8, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 112.0, "profit_loss": 360, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `10cd9c9b2f267a4d`／Learning State `a4078ae66b28`</sub>
