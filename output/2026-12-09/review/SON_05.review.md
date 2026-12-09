# 2026-12-09 SON_05 詳細反省（自動・実購入なし）

- 公式着順：10-8-4-3-5（上位3頭 [10, 8, 4]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 False；Pair条件付き3着 True
- 投資 800／返還 0／払戻 660／損益 -140／PFS 82.5%
- 参照：{"revision": "SON_05.r2", "ticket_sha256": "b037dec947a68999566f03f191282db7c1c89cfea7c4ac9f04c65b313abd15a5", "frozen_at": "2026-12-09T11:50:05.543289+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1750／損益 -4250／PFS 29.2%
- 参照：{"final_receipt_sha256": "a401f13c4e41940cd88782ce79730fd47b8898e460c28b573054540a05a886d9", "result_receipt_sha256": "ef90ad49ceee545f479763c1ceac83cda2cddfca5be675292f975440b9913bf3", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8561d8ffa713c849743ac4bdc47ee42ef7ef7e797c6914149d81b6c45aad5528", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 1750, "pfs": 12.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T02:51:36.210281+00:00", "source_receipt_sha256": "4da4767d6ce847a80b1c305da1a1575293fc83c06e8d27195471709630d43c31", "signed_final_at": "2026-12-09T02:51:48.738654+00:00", "delivered_ticket_sha256": "e9c9991dc5ba98845584a4ded68bdd6d89aea9ad693df2c4f748db830c47afe5", "settled_ticket_sha256": "a401f13c4e41940cd88782ce79730fd47b8898e460c28b573054540a05a886d9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [9]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 8, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 29.2, "profit_loss": -4250, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 29.2, "tickets": 60, "payout": 1750} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `67bfcc58b9a59cbc`／Learning State `6d81b1edb2ab`</sub>
