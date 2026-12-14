# 2026-12-14 KNZ_04 詳細反省（自動・実購入なし）

- 公式着順：9-6-5-1-7（上位3頭 [9, 6, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 5／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 1600／返還 0／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"revision": "KNZ_04.r2", "ticket_sha256": "547297d71a28b8b1a43ed353396c6a35d4c5041cbd2d14d3b727a4f99fa263b6", "frozen_at": "2026-12-14T15:32:20.248169+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 5780／損益 2780／PFS 192.7%
- 参照：{"final_receipt_sha256": "e162ce617c8c05d8eb4b71a004b33caf819f7375db925cc35c61d861f2735240", "result_receipt_sha256": "533eef2443f21bdd0ebee92b70d16a1928927b8f707625911b9f5bb5ae6cd1db", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c72f2d5931ecbed8525dd9870cc03d5833b3ec1a15a4bc39ac18edd8d8ef0dd3", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 36040, "pfs": 300.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T06:46:07.647625+00:00", "source_receipt_sha256": "b435a209959fe3b8b3d30bbfd66df03f864cc1ea49a5704d80813ab46b6d1f76", "signed_final_at": "2026-12-14T06:46:19.186739+00:00", "delivered_ticket_sha256": "b3cb1cc719c0ca831c921b86a333110a682d1bb6283230918c126dae81b06dd2", "settled_ticket_sha256": "e162ce617c8c05d8eb4b71a004b33caf819f7375db925cc35c61d861f2735240"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 6, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 192.7, "profit_loss": 2780, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f37f88b4dc2ae408`／Learning State `c8e526717ae5`</sub>
