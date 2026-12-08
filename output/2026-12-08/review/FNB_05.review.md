# 2026-12-08 FNB_05 詳細反省（自動・実購入なし）

- 公式着順：4-2-11-5-12（上位3頭 [4, 2, 11]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 4／3着 10；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_05.r2", "ticket_sha256": "a706181205ba69f072813762526797c4c1152368768626327a89ab3e0e39acb3", "frozen_at": "2026-12-08T16:00:10.004809+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 3780／損益 -2220／PFS 63.0%
- 参照：{"final_receipt_sha256": "a33116abd5369303d024ad6e0205eca8a01ef641b4068a1f29d82d718555480a", "result_receipt_sha256": "49e5b9690fb4b3c99b7f32f4469771726501b0e44bde808c187c299095d0fd38", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3dbfcde025447fb7f1f433e5430864ac64eb11d58d74c6a210b0606915cc9492", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 68120, "pfs": 436.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T07:02:38.620637+00:00", "source_receipt_sha256": "9e0b99de45f06c27459a8efc8b0e4a12d88ee10b6151059cc8a9df4c415455cf", "signed_final_at": "2026-12-08T07:02:52.097164+00:00", "delivered_ticket_sha256": "a8e999ca1a2bcb0dd9c1215a356ee7d6e597379e084bbae16e24342faadbb36b", "settled_ticket_sha256": "a33116abd5369303d024ad6e0205eca8a01ef641b4068a1f29d82d718555480a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 2, 11], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 63.0, "profit_loss": -2220, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 63.0, "tickets": 60, "payout": 3780} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `94174fb854128890`／Learning State `9062812e82b3`</sub>
