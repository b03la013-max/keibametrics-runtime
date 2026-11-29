# 2026-11-29 KOC_03 詳細反省（自動・実購入なし）

- 公式着順：2-7-5-11-6（上位3頭 [2, 7, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 870／損益 170／PFS 124.3%
- 参照：{"revision": "KOC_03.r2", "ticket_sha256": "f02e874558d30551746995235a9516612f26488be045fd8c57ac6182eb14bc15", "frozen_at": "2026-11-29T15:25:05.452142+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2270／損益 -3730／PFS 37.8%
- 参照：{"final_receipt_sha256": "3d8ae47f07ba910882420538b6d81ad8035da73a416ce413491e5735326f1bfe", "result_receipt_sha256": "97f1856cee21c85c38f499f6194735a5aeecb8024a34d574ac198e38ed74b292", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ea8fbe06616b8c81c2d81c92dec067275fd193a40c4a88f55ffb00a3d8b21790", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 2270, "pfs": 14.6}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T07:01:08.572889+00:00", "source_receipt_sha256": "ab79cb7ba919890913b0359f31fb208a17b3d0abb3b79c1f89195a76ad441227", "signed_final_at": "2026-11-29T07:01:21.811083+00:00", "delivered_ticket_sha256": "6e4d38b291ade1394a40f8ed507b33a9e80f4b62e480fea4351c384c594fc82f", "settled_ticket_sha256": "3d8ae47f07ba910882420538b6d81ad8035da73a416ce413491e5735326f1bfe"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 3, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スタークルージング）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 7, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 37.8, "profit_loss": -3730, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 37.8, "tickets": 60, "payout": 2270} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fe4abfde49814a45`／Learning State `ae42ba579e96`</sub>
