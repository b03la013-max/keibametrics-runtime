# 2026-12-01 MIZ_02 詳細反省（自動・実購入なし）

- 公式着順：2-5-12-3-4（上位3頭 [2, 5, 12]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_02.r2", "ticket_sha256": "0731246d82bc937b15221288c619bf8ed7eaa15504490b6bdc7f2c69e11c1b9f", "frozen_at": "2026-12-01T11:35:18.588463+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1170／損益 -4830／PFS 19.5%
- 参照：{"final_receipt_sha256": "ecd3d2bdab6c3ccc26940a3bdf7f1490c12e0eac841126ab9b0c16e31bf13c80", "result_receipt_sha256": "2927e7e69c2e16434962d6fd1b1c28976a4291ac783d305d9097dbcbd3fcfb67", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1b0f756b3a6e3835a331407618772e972862bc7511a46448e73f4575426c99ff", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 8450, "pfs": 54.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T03:12:08.478613+00:00", "source_receipt_sha256": "d4b91e4a93f9700f808563d93c78ed7c1fbcc8d5e0329e6001f06a4019e68727", "signed_final_at": "2026-12-01T03:12:21.162004+00:00", "delivered_ticket_sha256": "851d1f887ad7053dc040c97f8f9a0dd017420b478dc769c4141db60f53347ac6", "settled_ticket_sha256": "ecd3d2bdab6c3ccc26940a3bdf7f1490c12e0eac841126ab9b0c16e31bf13c80"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 12], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 19.5, "profit_loss": -4830, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 19.5, "tickets": 60, "payout": 1170} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `83a557a442e659a8`／Learning State `e5ba5417dc32`</sub>
