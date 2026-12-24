# 2026-12-24 URW_05 詳細反省（自動・実購入なし）

- 公式着順：11-3-6-4-2（上位3頭 [11, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 1／2着 9／3着 5；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 400／返還 400／払戻 130／損益 -270／PFS 32.5%
- 参照：{"revision": "URW_05.r2", "ticket_sha256": "6c2555feeab1797393c28a04a7d1c834ab7154f6005a69c1d5c5d19b3a14351b", "frozen_at": "2026-12-24T13:32:23.917377+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 7／3着 8；W True・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 2900／返還 100／払戻 0／損益 -2900／PFS 0.0%
- 参照：{"final_receipt_sha256": "af41ac19f5c8208a2be3db0a873c2d7fa5a27a86cf6b694f8abc6fc5587c1757", "result_receipt_sha256": "4dad889f9a0454d6b7dd1f7c3d9bc468a5918bd206a978e0fbc8ed90fa40f3c5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9b6c1f3a06ab3e42702ba2f92502ab8f7e38a865c4230cc9d26de1ae9adbc2ff", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 4500, "effective_invest": 11100, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T04:42:42.010534+00:00", "source_receipt_sha256": "0ab60914be2c5a8d72a61e0e6d6e68bb97433d9b1e6420f4014ca4b2e0f4a70e", "signed_final_at": "2026-12-24T04:42:55.549213+00:00", "delivered_ticket_sha256": "cf0c2ff6dedd06cff8460fc051cc9ff8d046e49bca8330a93ac9579f519ee597", "settled_ticket_sha256": "af41ac19f5c8208a2be3db0a873c2d7fa5a27a86cf6b694f8abc6fc5587c1757", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [12]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 8, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 2, "second_pre_rank": 7, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 3, 6], "rescues": ["P2_ROLE_RESCUE", "ORDERED_PAIR_RESCUE"], "suppor |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -2900, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 7} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2aae2c2bc9560850`／Learning State `2df0561e1632`</sub>
