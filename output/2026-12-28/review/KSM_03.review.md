# 2026-12-28 KSM_03 詳細反省（自動・実購入なし）

- 公式着順：5-2-3-1-8（上位3頭 [5, 2, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 190／損益 -510／PFS 27.1%
- 参照：{"revision": "KSM_03.r2", "ticket_sha256": "d4cc92a7134e8b8c63ff5b821152a03bcd85b2b5afd2d025b8b919a829821df4", "frozen_at": "2026-12-28T10:52:22.983790+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2480／損益 -3520／PFS 41.3%
- 参照：{"final_receipt_sha256": "9a3a6ae5a38d839a5bb4b74cab42f9b00d3706b1bf291a3b925f1f03b5e25e06", "result_receipt_sha256": "4f431a9d7df8885f786cd7ca23fde3612e4a97ec909c1d9d7eb7ea2d5cb2664a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0b9d195d4c6b4eb34754cceb47bea2196842878c8d15ae5a7b9f37f29fd3c870", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 2480, "pfs": 23.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-28T01:55:50.762730+00:00", "source_receipt_sha256": "d5efac59680e29979a5e617d9846b15d90c27ce388562be5b5f8c7e096609810", "signed_final_at": "2026-12-28T01:56:02.614961+00:00", "delivered_ticket_sha256": "8c106b438118137ec44b82ed107a2558656c66fcbb7fc7a1fd955d2ff9b5326f", "settled_ticket_sha256": "9a3a6ae5a38d839a5bb4b74cab42f9b00d3706b1bf291a3b925f1f03b5e25e06", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 3, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 2, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 41.3, "profit_loss": -3520, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 41.3, "tickets": 60, "payout": 2480} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d5d027ea1aae5720`／Learning State `ae441376c2b8`</sub>
