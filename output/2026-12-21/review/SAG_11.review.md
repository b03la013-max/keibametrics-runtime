# 2026-12-21 SAG_11 詳細反省（自動・実購入なし）

- 公式着順：11-5-8-3-1（上位3頭 [11, 5, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 9；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 110／損益 -590／PFS 15.7%
- 参照：{"revision": "SAG_11.r2", "ticket_sha256": "1593eae71084eeefc709827df3331194a7d420ce72ac2dc85a2b10b4f74a1d79", "frozen_at": "2026-12-21T19:43:34.617492+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 10；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 410／損益 -5590／PFS 6.8%
- 参照：{"final_receipt_sha256": "c7468da979df3c48733a3d95c9be1f68182d88c07e4901c843b334e1e57b5de5", "result_receipt_sha256": "824b40a69182b4711747314809186fef660aa8d9c1b6394434339c682218a3cb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1f39736067df1ddf2d04094727f3a31bb048899fd960256b8b33ab5c50a0d6c8", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 1220, "pfs": 8.5}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T11:12:09.433581+00:00", "source_receipt_sha256": "2de4cd4c3747c185f384d21f650b4346d877f796c50052b976dd2b4084fddbc3", "signed_final_at": "2026-12-21T11:12:24.464067+00:00", "delivered_ticket_sha256": "3cf92d9321dc5233d965139039c1bad060043fa516df9655dd4b0fd9fd8a2567", "settled_ticket_sha256": "c7468da979df3c48733a3d95c9be1f68182d88c07e4901c843b334e1e57b5de5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 5, 8], "rescues": ["PAIR_THIRD_RESCUE"], "supports": ["WINNER_ROLE_C |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 6.8, "profit_loss": -5590, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 6.8, "tickets": 60, "payout": 410} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c7662db278426fc2`／Learning State `e383fce5684f`</sub>
