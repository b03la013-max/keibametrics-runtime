# 2026-12-16 SON_09 詳細反省（自動・実購入なし）

- 公式着順：10-7-8-5-6（上位3頭 [10, 7, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 270／損益 -430／PFS 38.6%
- 参照：{"revision": "SON_09.r2", "ticket_sha256": "45081db869584924d49a74e35f1a9136fb0352d68a300161b5c23abf7432e706", "frozen_at": "2026-12-16T14:13:24.661901+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1230／損益 -1770／PFS 41.0%
- 参照：{"final_receipt_sha256": "3a145929812d95ad0c19cd74abba351c8c39368a6fd0fca2fa2cd81167c26c7a", "result_receipt_sha256": "0e888b3432e06de4db80179976ddec3fda19e38a7359d0f22c372253e3e161cf", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "08a7c869a34a06d876458445c159c2687d7d613409d8c90d39b192f4c5bf6857", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 1230, "pfs": 10.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T05:15:36.633016+00:00", "source_receipt_sha256": "e7396122343cd98d9493d0480ff9a9ab68fe2ba76a1f2c3339765d988b045e2e", "signed_final_at": "2026-12-16T05:15:45.841010+00:00", "delivered_ticket_sha256": "0ede443fc7d6fab6854d2f615d24786bdd354e7f340b0672e86d9aef8989df84", "settled_ticket_sha256": "3a145929812d95ad0c19cd74abba351c8c39368a6fd0fca2fa2cd81167c26c7a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.004} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 41.0, "profit_loss": -1770, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 41.0, "tickets": 30, "payout": 1230} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cfc69c2a7cdae161`／Learning State `213086f5d59e`</sub>
