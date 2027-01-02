# 2027-01-02 KAW_07 詳細反省（自動・実購入なし）

- 公式着順：6-9-11-12-7（上位3頭 [6, 9, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1040／損益 340／PFS 148.6%
- 参照：{"revision": "KAW_07.r2", "ticket_sha256": "54c126ae2cc4e8f8bb849c676810ffa0bde6ccc3017c8bb25a7f11dead0b3911", "frozen_at": "2027-01-02T13:32:07.627001+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 3720／損益 -2280／PFS 62.0%
- 参照：{"final_receipt_sha256": "221d99bd2c89451d8d6bf589267730a708bb9651ae497d546da394863d5b4d94", "result_receipt_sha256": "441a674f984311f3ffc2a8b850fcbad0f727fd523faefc60babf4ed3b70d998e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5692697c068d62bffb8b51705c7d8fed79fc6ea27dee84d06c89a05fd2fd1b8c", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 3720, "pfs": 23.8}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T04:53:08.482482+00:00", "source_receipt_sha256": "887fc39c858f73299b4c9d13947c7951e6f67030458ca13c47738215eed43070", "signed_final_at": "2027-01-02T04:53:20.619462+00:00", "delivered_ticket_sha256": "b688cc53b09bd32f4687fcf152c3bd8cf69914ae77e044f11fc5f158b736ffc6", "settled_ticket_sha256": "221d99bd2c89451d8d6bf589267730a708bb9651ae497d546da394863d5b4d94", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 9, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 62.0, "profit_loss": -2280, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 62.0, "tickets": 60, "payout": 3720} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b56c421006a608d7`／Learning State `d67ff774e7c0`</sub>
