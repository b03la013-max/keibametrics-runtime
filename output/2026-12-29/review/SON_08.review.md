# 2026-12-29 SON_08 詳細反省（自動・実購入なし）

- 公式着順：8-4-1-6-7（上位3頭 [8, 4, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 230／損益 -470／PFS 32.9%
- 参照：{"revision": "SON_08.r2", "ticket_sha256": "f150aa061d21e50dedcefc8efc08a93941dd985e336599fb19597506c844ac35", "frozen_at": "2026-12-29T13:33:19.918721+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 280／損益 -5720／PFS 4.7%
- 参照：{"final_receipt_sha256": "68083fc9631350adbfdeac1086231a842ff868147e56b3e8f29b6aa629d2a1fb", "result_receipt_sha256": "3f738f50bff7c3c2ab94647a8ae76e546fc7dcc933ddc8bebaf965fbb85c0f74", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "63b6f58200c3002384cfc51ba1db5106f46035e36aed3fa070cc4043affdbe20", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 690, "pfs": 6.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T04:51:39.898999+00:00", "source_receipt_sha256": "f39c11b354db27cfd794913ca62b2a6995c2d5592bad7e3671276289418e43e5", "signed_final_at": "2026-12-29T04:51:49.487145+00:00", "delivered_ticket_sha256": "25824502fe7d8a69e9683e98238449ceabc89386898f5a069e97707dccd64572", "settled_ticket_sha256": "68083fc9631350adbfdeac1086231a842ff868147e56b3e8f29b6aa629d2a1fb", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 4, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 4.7, "profit_loss": -5720, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 4.7, "tickets": 60, "payout": 280} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `482b6a393c8cd2cc`／Learning State `cdf5517edadd`</sub>
