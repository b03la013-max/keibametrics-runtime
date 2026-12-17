# 2026-12-17 KSM_07 詳細反省（自動・実購入なし）

- 公式着順：7-8-5-4-3（上位3頭 [7, 8, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 5；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 400／損益 -1200／PFS 25.0%
- 参照：{"revision": "KSM_07.r2", "ticket_sha256": "26ac2bcc3b123479963aca85c66b3310e2625fe49d7275d4e3b3b99c2b6176e7", "frozen_at": "2026-12-17T13:29:08.063564+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 400／損益 -2600／PFS 13.3%
- 参照：{"final_receipt_sha256": "7d32ad2541d53a0b42cf0e629e43e2b17ad7f2db482e9f2ef04295715fdbf482", "result_receipt_sha256": "bea479873a6956694c4944a42716fc8e0dc9e90f4f3d8778a48c678a07afa29e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5100554949cdccf8e940bfffd0c8c1edb51dc7b9c6fdd9d84988aa6232a12be5", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 2020, "pfs": 19.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T04:58:11.466120+00:00", "source_receipt_sha256": "258c0fa8c323849827cdddce164ac2ba535a0ccf5bfbbf0c82fe61ee0fd2d59e", "signed_final_at": "2026-12-17T04:58:23.857354+00:00", "delivered_ticket_sha256": "8caced36b22feb9aced7721540c85f7f4c5810ef19a53da40230d4eb76d64033", "settled_ticket_sha256": "7d32ad2541d53a0b42cf0e629e43e2b17ad7f2db482e9f2ef04295715fdbf482"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（タイセイバウンス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 8, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 13.3, "profit_loss": -2600, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.3, "tickets": 30, "payout": 400} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0976429ace2f0f35`／Learning State `7996d1557ee8`</sub>
