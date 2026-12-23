# 2026-12-23 NGY_09 詳細反省（自動・実購入なし）

- 公式着順：6-2-3-7-1（上位3頭 [6, 2, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1070／損益 370／PFS 152.9%
- 参照：{"revision": "NGY_09.r2", "ticket_sha256": "026b9274f38b1070d8a85625197a3129fc15f722a40338f6fc2154b008d5a709", "frozen_at": "2026-12-23T18:22:18.581722+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1870／損益 -1130／PFS 62.3%
- 参照：{"final_receipt_sha256": "4b155b61ebcc072fa176e791a7721f39492a7dbdb14016a0e773a7d2e8372c5d", "result_receipt_sha256": "883ed1385fa9e791f59dc1768525d74e23147c5bab69bdca9aafff991837ad73", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2b22e9e5228b3f2d677f214e088c217797c25b58f6fedd5c572dab02c2af63ae", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1870, "pfs": 20.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T09:23:49.568810+00:00", "source_receipt_sha256": "f515d26509033cce27f1d4e0d2df4e93e48376abb6262c5433a6d658e8f8ddb7", "signed_final_at": "2026-12-23T09:23:57.230910+00:00", "delivered_ticket_sha256": "44aa71ab0da46f0b068708426c63912f7a0c7fd016084a391f52976640409e66", "settled_ticket_sha256": "4b155b61ebcc072fa176e791a7721f39492a7dbdb14016a0e773a7d2e8372c5d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ウィットビーアビー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 2, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 62.3, "profit_loss": -1130, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 62.3, "tickets": 30, "payout": 1870} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0ecaaea811efcd4a`／Learning State `d896a06c4889`</sub>
