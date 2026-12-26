# 2026-12-26 KOC_03 詳細反省（自動・実購入なし）

- 公式着順：7-8-2-3-6（上位3頭 [7, 8, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 4／2着 2／3着 5；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 0／返還 700／払戻 0／損益 0／PFS None%／NO-BET FULL_REFUND_NON_STARTER
- 参照：{"revision": "KOC_03.r2", "ticket_sha256": "41f40a36a2d4270e8177e0ab62ad621963e9d3eec94450c76053b7939e5da6e0", "frozen_at": "2026-12-26T15:26:28.266379+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 2／3着 3；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 1600／返還 4400／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"final_receipt_sha256": "993264363a734dff764327004fe5d140ac11524d3cd341c26b107fd7f2b432cf", "result_receipt_sha256": "b9c02e17db78272a087e3521b0738d16c2c867b0a5ef63d20a59f03364ad7090", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c318ba660791623f8466c73de0d32384513433aa87551a1e9a3d45564bf48170", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 6900, "effective_invest": 6300, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T06:35:54.519932+00:00", "source_receipt_sha256": "c6f411c83e6f3056e37ce11985e62bf4044dedd0671604aadb1cb8e26035c221", "signed_final_at": "2026-12-26T06:36:08.443407+00:00", "delivered_ticket_sha256": "e718076fcf85ed9bbe68e0a98a7878de3270e5ce6dd7c5d9fa4bd2ae0d4a2bff", "settled_ticket_sha256": "993264363a734dff764327004fe5d140ac11524d3cd341c26b107fd7f2b432cf", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 6, "HPI-L": 4}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 8, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -1600, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5feba5d938acbdba`／Learning State `c287fceba674`</sub>
