# 2026-12-07 FNB_07 詳細反省（自動・実購入なし）

- 公式着順：10-6-3-8-4（上位3頭 [10, 6, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 5／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1260／損益 560／PFS 180.0%
- 参照：{"revision": "FNB_07.r2", "ticket_sha256": "91ac1df587841faa7db0295ae3a50e1c2f909371546c1f691248934d3ca8e20b", "frozen_at": "2026-12-07T17:11:25.035119+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4930／損益 -1070／PFS 82.2%
- 参照：{"final_receipt_sha256": "f859029e9cb88aa39bc479c1f97f68a578bdadb0612d37d28d11fc7c9066202d", "result_receipt_sha256": "d4599d8714fcea4ab3bbff9c7a92e46b7ad9694eff7daa6e97ade6154d9fed4b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fbea78e2dec433d60651e4a6880be584e0e598b13b88bab164d8e4f1564aa0b9", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 4930, "pfs": 31.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T08:14:27.188437+00:00", "source_receipt_sha256": "b1edf37a9e55b3498a568a916fa8233c0f6e80cdc858bc0a63207aea936ccd22", "signed_final_at": "2026-12-07T08:14:40.140065+00:00", "delivered_ticket_sha256": "c7a74be28a186390866e056236216a25ff8432b5e1dd587346c2fbc49b475d72", "settled_ticket_sha256": "f859029e9cb88aa39bc479c1f97f68a578bdadb0612d37d28d11fc7c9066202d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 6, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 82.2, "profit_loss": -1070, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 82.2, "tickets": 60, "payout": 4930} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `961d56ea15496561`／Learning State `5659744897c1`</sub>
