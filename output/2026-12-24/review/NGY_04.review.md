# 2026-12-24 NGY_04 詳細反省（自動・実購入なし）

- 公式着順：2-9-4-7-12（上位3頭 [2, 9, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 4／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_04.r2", "ticket_sha256": "d5eb5350575b6f46a34261d3567b0e240ce78cde2c159acaf74648dc7892498a", "frozen_at": "2026-12-24T15:15:22.122586+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1390／損益 -1610／PFS 46.3%
- 参照：{"final_receipt_sha256": "0215b20a6effded4cbcf3852466bc5a7a1ebbe55ee779958a7d8e5c700ece03e", "result_receipt_sha256": "5ee8a7ae451546193b643726362ce61bc3a3d7c265b84ada1a10e9aec8f2e29e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6a66bafcb2371140387379c363b03ebc0fe926df3b41983d6464eb22d5b64dbe", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 11280, "pfs": 72.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T06:16:30.048574+00:00", "source_receipt_sha256": "640627e2c82c36ae46361bcd6b7f7e6d91ed78684ca13a60feecd58288f999b0", "signed_final_at": "2026-12-24T06:16:44.060360+00:00", "delivered_ticket_sha256": "0acc01522be36729b2ea1aa7851e42a0e930980e3711374ef568d544f67af7b0", "settled_ticket_sha256": "0215b20a6effded4cbcf3852466bc5a7a1ebbe55ee779958a7d8e5c700ece03e", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 9, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 46.3, "profit_loss": -1610, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 46.3, "tickets": 30, "payout": 1390} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `acb78dc6a8c6e95f`／Learning State `2c73678575b3`</sub>
