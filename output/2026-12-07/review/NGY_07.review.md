# 2026-12-07 NGY_07 詳細反省（自動・実購入なし）

- 公式着順：7-9-4-12-10（上位3頭 [7, 9, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 4／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 0／返還 700／払戻 0／損益 0／PFS None%／NO-BET NO_TICKETS
- 参照：{"revision": "NGY_07.r2", "ticket_sha256": "483b024020780a6084d15885a2592f3ebe641273984f711af9d587d1040634a9", "frozen_at": "2026-12-07T16:55:07.878708+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 2100／返還 3900／払戻 1110／損益 -990／PFS 52.9%
- 参照：{"final_receipt_sha256": "9c98d3e332675ce56653f9ca01479f744af3b1fd31d64cd6bd1bae41b5852751", "result_receipt_sha256": "04eb9ef4c8f63874e48147fc160c2d9e2b15b6c3b9279660815ccabe62f93486", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "42b4d6a0a4da86fa28bec6bb57dd8234f36260ecc8616c6d72da1e3f79fa5828", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 8700, "effective_invest": 6900, "payout": 5130, "pfs": 74.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T07:58:39.673491+00:00", "source_receipt_sha256": "8ac9956a2fe34471c361627a464a33c1e01932f309758ad46c661e6c87bca8a8", "signed_final_at": "2026-12-07T07:58:52.417584+00:00", "delivered_ticket_sha256": "e802d69701b3b671235333c36ab701e2362e6591808541371e3da68b5fe3f7ba", "settled_ticket_sha256": "9c98d3e332675ce56653f9ca01479f744af3b1fd31d64cd6bd1bae41b5852751"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 9, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 52.9, "profit_loss": -990, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 52.9, "tickets": 60, "payout": 1110} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `adf0adc5db3a5c6d`／Learning State `22a6b530dfa9`</sub>
