# 2026-12-08 NGY_08 詳細反省（自動・実購入なし）

- 公式着順：8-10-4-9-1（上位3頭 [8, 10, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 9；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1940／損益 1240／PFS 277.1%
- 参照：{"revision": "NGY_08.r2", "ticket_sha256": "5c4931179df488f81f65e17b97e6f9a3d53c940a5a245eeec53642436af32165", "frozen_at": "2026-12-08T17:21:13.916795+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 9；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 340／損益 -5660／PFS 5.7%
- 参照：{"final_receipt_sha256": "1c445931c47ddecf7906fa610561ace545f054c73a32198c35a5210c155ceee4", "result_receipt_sha256": "0845a4ba746a8d1ada524ce935b100b1ecfd1fd62ac40634b8e884c7e3526e06", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "569b942e400a674c71b441f4a275bba1a4002e08fae4d19bf6c83ffb9f600c85", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3030, "pfs": 23.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T08:22:46.211255+00:00", "source_receipt_sha256": "65de8fed99e59e5cbeba9af352fedb4f33be086fed1c603d418143d9ed203ca4", "signed_final_at": "2026-12-08T08:22:58.453468+00:00", "delivered_ticket_sha256": "3d6a7862b7fde0b2cf37efa59677218d1187399ed19f48d61c784666af55472f", "settled_ticket_sha256": "1c445931c47ddecf7906fa610561ace545f054c73a32198c35a5210c155ceee4"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [2]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 10, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 5.7, "profit_loss": -5660, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 5.7, "tickets": 60, "payout": 340} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e7cb69ea3f8107d1`／Learning State `bd69b6fbe3a4`</sub>
