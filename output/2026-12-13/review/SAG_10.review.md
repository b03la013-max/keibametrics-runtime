# 2026-12-13 SAG_10 詳細反省（自動・実購入なし）

- 公式着順：7-5-9-8-6（上位3頭 [7, 5, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 7／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_10.r2", "ticket_sha256": "e768a1c40e09bad4a2840201a5062daa2a7a1ba2a1de1b975e885b713bf84751", "frozen_at": "2026-12-13T19:32:24.657189+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 600／損益 -2400／PFS 20.0%
- 参照：{"final_receipt_sha256": "c66e9cc9fddba36e405c2c058ff1ded59cbf77082f926b6eddee53e616e8b254", "result_receipt_sha256": "6fb2375da7b7833897ea9feb3b1644a0878ae97976db6221d2116511124ba494", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2544feec6d5ad68b487f9ebd5f1bef4f26b1441b47b7af6e9ede646bb43b1df3", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 3080, "pfs": 25.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T10:49:07.026311+00:00", "source_receipt_sha256": "832eae892c1aa0eccc724c9edf042e39d7c7adedfed78e4993e64044eb8a0ae6", "signed_final_at": "2026-12-13T10:49:29.859400+00:00", "delivered_ticket_sha256": "0513b0d0ccc57cde6430e4b10df6c9c3daf3cad9f0226b34f70fefed0a165c84", "settled_ticket_sha256": "c66e9cc9fddba36e405c2c058ff1ded59cbf77082f926b6eddee53e616e8b254"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 5, "T3I-L": 1, "HPI-L": 4}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 5, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 20.0, "profit_loss": -2400, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 20.0, "tickets": 30, "payout": 600} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `50918cb30ffa2fa1`／Learning State `2f3a2a00add1`</sub>
