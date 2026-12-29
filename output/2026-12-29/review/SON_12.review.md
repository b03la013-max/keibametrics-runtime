# 2026-12-29 SON_12 詳細反省（自動・実購入なし）

- 公式着順：4-2-6-10-8（上位3頭 [4, 2, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 800／返還 0／払戻 490／損益 -310／PFS 61.2%
- 参照：{"revision": "SON_12.r2", "ticket_sha256": "4bc03fb6b3bf15045f02c0111ef82c848557dac107de2d253d6e623b86facc4f", "frozen_at": "2026-12-29T15:58:02.639833+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 300／損益 -5700／PFS 5.0%
- 参照：{"final_receipt_sha256": "983ed3aedbaa008dec285c749e422eb0516157e8c31194c83719b57f9f2537cd", "result_receipt_sha256": "8f3a55a7415d7268212c0aa2472a848fe4727233ddce08b87dab6c25782dc775", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bdc6bc8b86a88689c40461a485d9dfdc10aa2b6d9ae7b2c7e7da4095a521f85d", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 3350, "pfs": 21.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T07:03:57.459092+00:00", "source_receipt_sha256": "59286b54bca685360104d695ac94b2c382fee6bb6a6eb58a516354817b963cd1", "signed_final_at": "2026-12-29T07:04:11.717984+00:00", "delivered_ticket_sha256": "45c085c4718d9e2d07e7ee71cea2df26e081d99415d72ff570913883c1ba4faf", "settled_ticket_sha256": "983ed3aedbaa008dec285c749e422eb0516157e8c31194c83719b57f9f2537cd", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 2, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 2, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 5.0, "profit_loss": -5700, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 5.0, "tickets": 60, "payout": 300} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b675a7853b6cd2a7`／Learning State `cdb9bf7e1c06`</sub>
