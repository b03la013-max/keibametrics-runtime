# 2026-12-16 KAW_12 詳細反省（自動・実購入なし）

- 公式着順：1-4-14-13-5（上位3頭 [1, 4, 14]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 410／損益 -290／PFS 58.6%
- 参照：{"revision": "KAW_12.r2", "ticket_sha256": "fc777fe3c65f3a0be172c5e0b1805c3b54861703a298bd23761d249eb4cc616d", "frozen_at": "2026-12-16T20:06:56.912406+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1520／損益 -1480／PFS 50.7%
- 参照：{"final_receipt_sha256": "f3113c3b32297f3325e3c2c1200bfba588e994ffd401d381077c41e734c5c9db", "result_receipt_sha256": "908bfd9be86c5e2059f8d5497b5e64e3328e70890618db3bd64fe8da4f4cfe13", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4097c3a2b53b5c8e06b3c5b1d398736ea6ee207d6c267750f6c49d3da296ab60", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 23260, "pfs": 129.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T11:10:18.952064+00:00", "source_receipt_sha256": "46645d2270f98ff4fe7f5d31f0803278991522b23d50534bd0074da541c26922", "signed_final_at": "2026-12-16T11:10:36.800955+00:00", "delivered_ticket_sha256": "1a0576e184e0bb439d96c092660aa8d3131594c8c1cd9b980e523ec8dfa0d34d", "settled_ticket_sha256": "f3113c3b32297f3325e3c2c1200bfba588e994ffd401d381077c41e734c5c9db"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 4, 14], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 50.7, "profit_loss": -1480, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 50.7, "tickets": 30, "payout": 1520} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9c7f6f77d0900625`／Learning State `cd99a6a25718`</sub>
