# 2026-12-07 FNB_12 詳細反省（自動・実購入なし）

- 公式着順：9-5-14-4-3（上位3頭 [9, 5, 14]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 1／2着 7／3着 11；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "FNB_12.r2", "ticket_sha256": "0aae9decffe23a453ed338da5e9a6c7fced5c27c338809d54a4871a7384dedcf", "frozen_at": "2026-12-07T20:05:57.479927+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 10／3着 5；W True・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "2070eca7df41e5bae38f6d70d63de73b312d7d17a636057bad116e8f220818c7", "result_receipt_sha256": "490b829bc3dfda2af97d7e832bbf4a94b5d76b5059339cabcf902bf66d93eb10", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "131c103fdb86d844934ae22b566ec07c32e3a93f4be7339c2a2ca4464364a2a7", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 5190, "pfs": 28.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T11:09:00.887927+00:00", "source_receipt_sha256": "7569b7ba81d1233b582c1151f926c145d2c75b3e661de0885d71eff175991890", "signed_final_at": "2026-12-07T11:09:17.623239+00:00", "delivered_ticket_sha256": "fb3be5bfd8f49c08653118b04ad4a4d8fac5abab1383a38ff166b4e628e3b7f5", "settled_ticket_sha256": "2070eca7df41e5bae38f6d70d63de73b312d7d17a636057bad116e8f220818c7"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 2, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（タツノスカイ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 1, "second_pre_rank": 10, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 5, 14], "rescues": ["P2_ROLE_RESCUE", "ORDERED_PAIR_RESCUE"], "suppor |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_ |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 10} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b8a53b1f66458b86`／Learning State `60f833e4bf68`</sub>
