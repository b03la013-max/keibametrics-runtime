# 2026-12-08 FNB_12 詳細反省（自動・実購入なし）

- 公式着順：13-11-3-8-4（上位3頭 [13, 11, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 5／2着 9／3着 6；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_12.r2", "ticket_sha256": "78dd21fb1ace00bd76afa47890b647aba1daa1ec4ca7ec0c9e820327506c73b8", "frozen_at": "2026-12-08T20:05:10.055633+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 8／3着 10；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "82f986ae37f591a5c9aea77e6f50edf36699aad8c96ef67c51598d19aa428d24", "result_receipt_sha256": "b136908abba3b1c362b976eb64002e71e2f7aab7389a310f9c43e01342e977c2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "300cde700612cc22d62b6175c37d8072af574d43af8d7219c1c3a14abc495218", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T11:08:26.245075+00:00", "source_receipt_sha256": "d56bceb14a7d9b464f0be76d55236dec0bd981a6f75df0cd8654be822e9ed1e2", "signed_final_at": "2026-12-08T11:08:41.023795+00:00", "delivered_ticket_sha256": "17e2a77f6bf79e2f6a67e7f9cdfa0fc4f555f2520080688763e0d7cdb53480f6", "settled_ticket_sha256": "82f986ae37f591a5c9aea77e6f50edf36699aad8c96ef67c51598d19aa428d24"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 4, "SRI-L": 3, "T3I-L": 11, "HPI-L": 6}, "ruled_neutral_share": 0.002} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（モモンウールー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 8, "third_pre_rank": 10, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [13, 11, 3], "rescues": ["P2_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFIRM |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `19a4f89af5d83371`／Learning State `b25875a78c57`</sub>
