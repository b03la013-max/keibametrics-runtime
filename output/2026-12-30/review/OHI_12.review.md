# 2026-12-30 OHI_12 詳細反省（自動・実購入なし）

- 公式着順：7-14-15-11-2（上位3頭 [7, 14, 15]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 9／2着 4／3着 13；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_12.r2", "ticket_sha256": "6469f22686c9fb3034696f70cfdae0183517b3477ce987d9be5d2f9be3053e25", "frozen_at": "2026-12-30T17:10:57.723215+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 8／2着 5／3着 13；W False・P2 True・P3 True
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "9da877b81241551a73818d18a91d21a55cc9f9b298ed5b537a1f253097a9ddbf", "result_receipt_sha256": "998872d77068bf96c11e601a75b3961f63f64cb25b510d78e1908bbaf1ea6fba", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5539f013d9f981811e7eedfca143c286ac292a030a44719d063e6ca118ed6f58", "signed_final_ticket_count": 204, "signed_final_total_investment": 20400, "signed_final_settlement": {"invest": 20400, "refund": 0, "effective_invest": 20400, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T08:20:10.383453+00:00", "source_receipt_sha256": "a1dd1edd112cffc18aabaf73b6458a764df1715f17a766aa9257b5d686fe2f01", "signed_final_at": "2026-12-30T08:20:22.474714+00:00", "delivered_ticket_sha256": "6a859784c8ebe9fd637c561f565be1eb9f8848ddae06467aea656819473f7d8a", "settled_ticket_sha256": "9da877b81241551a73818d18a91d21a55cc9f9b298ed5b537a1f253097a9ddbf", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 8, "TPI-L": 11, "SRI-L": 4, "T3I-L": 16, "HPI-L": 7}, "ruled_neutral_share": 0.106} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 8, "second_pre_rank": 5, "third_pre_rank": 13, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 14, 15], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CO |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 8, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f8f5c9153785a88f`／Learning State `5b7d18f9f76c`</sub>
