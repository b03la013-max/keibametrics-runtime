# 2026-12-31 KOC_06 詳細反省（自動・実購入なし）

- 公式着順：8-11-3-4-10（上位3頭 [8, 11, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 100／損益 -600／PFS 14.3%
- 参照：{"revision": "KOC_06.r2", "ticket_sha256": "913b0715b8a20936abc1abf93c58683131c80a811b8946580af8fab509f6c2b6", "frozen_at": "2026-12-31T15:37:27.742485+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2590／損益 -3410／PFS 43.2%
- 参照：{"final_receipt_sha256": "2b24325f7cd2793776e98f15322d69b62e56bb0d1aa0b425c7e1bb5b65590e9e", "result_receipt_sha256": "53cd3927a8bfa649d80f93925c8c0c330a0f8d3f2cf6e9387e88c0c662253a12", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a3c1b411dc3647dd1eff767fe1c13d2d6443b9412df170dc77958c8615246237", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2590, "pfs": 18.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T06:39:21.572546+00:00", "source_receipt_sha256": "80be7e6fc4ea4b13c15eab926eb75dbd734404d7a8462e20712d510ca5d1dc5c", "signed_final_at": "2026-12-31T06:39:30.226503+00:00", "delivered_ticket_sha256": "b884de00050768712879a1f7dafff469fa1f3ef290ba11ebe28275b42b308bc5", "settled_ticket_sha256": "2b24325f7cd2793776e98f15322d69b62e56bb0d1aa0b425c7e1bb5b65590e9e", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 11, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 43.2, "profit_loss": -3410, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 43.2, "tickets": 60, "payout": 2590} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d5834afdb86f15dd`／Learning State `fd98b859a3a9`</sub>
