# 2026-12-29 KSM_08 詳細反省（自動・実購入なし）

- 公式着順：5-4-7-6-3（上位3頭 [5, 4, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 3／2着 4／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 410／損益 -290／PFS 58.6%
- 参照：{"revision": "KSM_08.r2", "ticket_sha256": "0100d467ebc7cbcd2f6214cd6a36a0b8376b3825c1fee9e3dcfd30a464b68d0d", "frozen_at": "2026-12-29T13:48:23.500405+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5920／損益 -80／PFS 98.7%
- 参照：{"final_receipt_sha256": "305be2e54c49610fd6e2a33d16106070e4aa37fd747755498e599dde9ed9d96f", "result_receipt_sha256": "1bffffe7e39a3711974700ba981f822db03ebf3bee117283300a6beb09268008", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "dd040c8e97f687b5483cf1ae82b445facee27774cff460e647221df90a550859", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 5920, "pfs": 65.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T04:53:40.161235+00:00", "source_receipt_sha256": "004bb3d9127a5241357bc12133053cac60d4b57625bb1387c8a5c22c14bb9f9c", "signed_final_at": "2026-12-29T04:53:48.189150+00:00", "delivered_ticket_sha256": "c103474cb7989a7fb23ad6c064a7a532f9ad9a2d3aea008ff31a98b4176df2db", "settled_ticket_sha256": "305be2e54c49610fd6e2a33d16106070e4aa37fd747755498e599dde9ed9d96f", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 4, 7], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 98.7, "profit_loss": -80, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 98.7, "tickets": 60, "payout": 5920} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1e681b78e9c9ee46`／Learning State `68f7724a1683`</sub>
