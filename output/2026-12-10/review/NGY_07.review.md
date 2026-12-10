# 2026-12-10 NGY_07 詳細反省（自動・実購入なし）

- 公式着順：12-10-5-9-11（上位3頭 [12, 10, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 620／損益 -80／PFS 88.6%
- 参照：{"revision": "NGY_07.r2", "ticket_sha256": "6cd2efb6f6cb4107c22a1419b11627b465c7cf16773dc18e40ccea8ee2b33aa5", "frozen_at": "2026-12-10T16:56:31.649411+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1760／損益 -1240／PFS 58.7%
- 参照：{"final_receipt_sha256": "328ad167468871556fd864f23ebaaabcfd311d3f81f6098ffd4341b0aea218ad", "result_receipt_sha256": "3981a98d60d61abbcc5c095226af4ff21be90e5f2ca200a4cbb97275e6e465e9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7a1e597ed1d2611c5a2ba54b9799272550711bbc6b1634f567b6210ce4bd84a9", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 1760, "pfs": 11.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T07:57:16.900660+00:00", "source_receipt_sha256": "b8b69ab52696a6fe9dedbfd8d6e77f193bba7df0f6cd80c248de63e676f1fb04", "signed_final_at": "2026-12-10T07:57:30.695936+00:00", "delivered_ticket_sha256": "ec887036181d28d098b75429c6d65cab4c96f4a93b6efab6fe158fbec0f2acd0", "settled_ticket_sha256": "328ad167468871556fd864f23ebaaabcfd311d3f81f6098ffd4341b0aea218ad"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 7, "HPI-L": 1}, "ruled_neutral_share": 0.075} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 10, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 58.7, "profit_loss": -1240, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 58.7, "tickets": 30, "payout": 1760} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4bd3a849f90abac3`／Learning State `370eb727ce66`</sub>
