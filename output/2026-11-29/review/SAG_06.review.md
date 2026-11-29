# 2026-11-29 SAG_06 詳細反省（自動・実購入なし）

- 公式着順：1-3-5-6-4（上位3頭 [1, 3, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1300／損益 600／PFS 185.7%
- 参照：{"revision": "SAG_06.r2", "ticket_sha256": "3dd74f85631fe17ecdc80f4fde4e97fe2dc01d403b3ce644f9071c65fb2eb566", "frozen_at": "2026-11-29T17:25:44.716676+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5970／損益 -30／PFS 99.5%
- 参照：{"final_receipt_sha256": "5e77f3e40ec0844305347b37e5d0d9ba37ab7560a4ae29d216300d7445aef0aa", "result_receipt_sha256": "7dd387c7888b9fa6b2436af2dca49f79a9b5cc4367adb971f1f911ed2238cf1c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b7d050dc773f9e46b3c6b1499f0d0106eca0688a8904151c3bf24bdb2c9b6164", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 5970, "pfs": 49.8}, "effective_revision": "REVISION_1", "source_at": "2026-11-29T08:27:20.014429+00:00", "source_receipt_sha256": "318fdef9601f0da0030797c03a049f3e6872c8f3ce0097da5712a7f22d23cdc2", "signed_final_at": "2026-11-29T08:27:30.913852+00:00", "delivered_ticket_sha256": "3edd9d04c42d71d9e72fe88273b3f18b20f13359ba3821f930e0a2c2223bf8a5", "settled_ticket_sha256": "5e77f3e40ec0844305347b37e5d0d9ba37ab7560a4ae29d216300d7445aef0aa"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 3, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 99.5, "profit_loss": -30, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 99.5, "tickets": 60, "payout": 5970} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8aaef38a6210926f`／Learning State `e7a814065f66`</sub>
