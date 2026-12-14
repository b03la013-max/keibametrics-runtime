# 2026-12-14 KNZ_06 詳細反省（自動・実購入なし）

- 公式着順：5-9-2-8-3（上位3頭 [5, 9, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 3／2着 5／3着 7；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_06.r2", "ticket_sha256": "70275185de7ef368d6a8a2ffa497e8cf4845b1e34f9adeb068970cf38f34dd2a", "frozen_at": "2026-12-14T16:57:02.902970+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 5／3着 3；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "3c6c2b38424df3a9d30a0121a8a65d547ffc4954e3f28bff9cfac666b55b2fd6", "result_receipt_sha256": "ea49fb07cf4190038b964d769b68d00bafe642c61e207c4d9f5c07ba6296de6b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "01d387188fdf6d22be5d48e51edc06b28279000df7b3823cca8ba11c87d298a8", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T08:02:33.113022+00:00", "source_receipt_sha256": "8248ab0ddaadcec042caad767213cb0451dfd5666263dc95532edbd96abf5224", "signed_final_at": "2026-12-14T08:02:41.911649+00:00", "delivered_ticket_sha256": "0f897a4e954729b14c9f63130359783cfbeefa573d490d05457b2b5c64ae5dc6", "settled_ticket_sha256": "3c6c2b38424df3a9d30a0121a8a65d547ffc4954e3f28bff9cfac666b55b2fd6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 3, "HPI-L": 4}, "ruled_neutral_share": 0.077} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スペシャルサンデー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 9, 2], "rescues": ["WINNER_ROLE_RESCUE"], "supports": ["P2_ROLE_CONFI |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `08bc782f46497ef0`／Learning State `2affd1ce3543`</sub>
