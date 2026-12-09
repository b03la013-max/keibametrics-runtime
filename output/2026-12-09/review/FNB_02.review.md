# 2026-12-09 FNB_02 詳細反省（自動・実購入なし）

- 公式着順：7-8-2-4-10（上位3頭 [7, 8, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 650／損益 -50／PFS 92.9%
- 参照：{"revision": "FNB_02.r2", "ticket_sha256": "58dcc8728e6cf9b70406c998d2738341870ce39e8c5d26cb044cdcf3532abf94", "frozen_at": "2026-12-09T14:26:08.192288+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2510／損益 -3490／PFS 41.8%
- 参照：{"final_receipt_sha256": "bc747fc8092c0fb6589449c44bf23276e0ea0afc4692e4d23935699e91273170", "result_receipt_sha256": "8388fffa7de59208ff2f46e76f0ad480579ee06263bd32b22ba4d30094fef572", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "affd9348a69716e43076ced248f3c2a0f85fdaa737fc530d49bf406adbdf4a83", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2510, "pfs": 19.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T05:27:38.900107+00:00", "source_receipt_sha256": "61a9c46a8229981b096111bce305bdc5cded72832f51f6318643c2e4a0269adb", "signed_final_at": "2026-12-09T05:27:53.111510+00:00", "delivered_ticket_sha256": "21d82f855b7fe664d4b1aa3c18e1582f7f717189688fa1dd4e1b25fa0066171c", "settled_ticket_sha256": "bc747fc8092c0fb6589449c44bf23276e0ea0afc4692e4d23935699e91273170"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ポッドフォレスト）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 8, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 41.8, "profit_loss": -3490, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 41.8, "tickets": 60, "payout": 2510} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `86396b7591da69ba`／Learning State `f9c86fca73fe`</sub>
