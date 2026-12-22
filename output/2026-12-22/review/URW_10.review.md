# 2026-12-22 URW_10 詳細反省（自動・実購入なし）

- 公式着順：12-2-4-8-3（上位3頭 [12, 2, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 5／2着 1／3着 10；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 100／返還 600／払戻 0／損益 -100／PFS 0.0%
- 参照：{"revision": "URW_10.r2", "ticket_sha256": "883dc18da44b87c5a3c993d95a12f90f6928e18a6391af5cf0620d90cf863a17", "frozen_at": "2026-12-22T16:39:54.622551+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 6／2着 3／3着 11；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 2400／返還 3600／払戻 0／損益 -2400／PFS 0.0%
- 参照：{"final_receipt_sha256": "cfd44360d46798a2fb264095603e1bd73b2268efcedd388f5baef7a2fe0abc89", "result_receipt_sha256": "d5e9c2f74fcf375184013b28acee6bc49d9652791f474a071ee092898d7262aa", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d2be6c480610ab9e0fa68f51ebfacc7bef626f8febd906ef39fcd410f778c8d9", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 7900, "effective_invest": 7700, "payout": 14140, "pfs": 183.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T07:48:07.783399+00:00", "source_receipt_sha256": "0882c168bb31d3bb2b3b43218ef2425aa3c5bafbf4e12198f3c46f759df9194c", "signed_final_at": "2026-12-22T07:48:18.456153+00:00", "delivered_ticket_sha256": "5a6c79d4d9f706c6a6d365aae8dbabb9708c1f5dce871a96905c1b5f61416cf7", "settled_ticket_sha256": "cfd44360d46798a2fb264095603e1bd73b2268efcedd388f5baef7a2fe0abc89"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [6]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 3, "T3I-L": 10, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 6, "second_pre_rank": 3, "third_pre_rank": 11, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 2, 4], "rescues": ["WINNER_ROLE_RESCUE", "ORDERED_PAIR_RESCUE"], "su |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -2400, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 6, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `23b0b6966f66f725`／Learning State `6db33bfcd7f2`</sub>
