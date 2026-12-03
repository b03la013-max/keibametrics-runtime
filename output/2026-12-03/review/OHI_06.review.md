# 2026-12-03 OHI_06 詳細反省（自動・実購入なし）

- 公式着順：2-3-5-10-8（上位3頭 [2, 3, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 400／損益 -300／PFS 57.1%
- 参照：{"revision": "OHI_06.r2", "ticket_sha256": "88cfd6b438bb06570ad36eaefac31dea1f8b82279b6f6184b005bf1348ac2165", "frozen_at": "2026-12-03T16:27:18.949221+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1910／損益 -4090／PFS 31.8%
- 参照：{"final_receipt_sha256": "67d60639145322e46e4e7a4be65eceeebd7659aa2d41164d4356bd773ab440f1", "result_receipt_sha256": "a7f50d26529a4f992242c561b5a8ce3cc7f6d7e9ad0f6ce1cf1c170007aaaac7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "489346f2cb854413e4609673e738e806032592131929cdd07176604250f6790c", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 1910, "pfs": 15.9}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T08:04:28.970210+00:00", "source_receipt_sha256": "99b467bdccd5d667cbc8c6c6273aa7b856e6131ceaf4c3cb49342e677b540a61", "signed_final_at": "2026-12-03T08:04:40.326632+00:00", "delivered_ticket_sha256": "8adb8f7fa9a6c320cef82d9471cf79791b94fa4699873e20b96a885f4dd0e152", "settled_ticket_sha256": "67d60639145322e46e4e7a4be65eceeebd7659aa2d41164d4356bd773ab440f1"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 3, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 31.8, "profit_loss": -4090, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 31.8, "tickets": 60, "payout": 1910} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `14458914992d18b5`／Learning State `b2f0922e04f3`</sub>
