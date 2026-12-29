# 2026-12-29 OHI_07 詳細反省（自動・実購入なし）

- 公式着順：3-6-5-9-1（上位3頭 [3, 6, 5]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 6／2着 7／3着 14；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_07.r2", "ticket_sha256": "2ed548d33d5889cf174176622ce7bfda51c9cf5412a11b94dd919154e3d3da61", "frozen_at": "2026-12-29T13:47:22.597141+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 6／2着 1／3着 14；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 520／損益 -5480／PFS 8.7%
- 参照：{"final_receipt_sha256": "41d8a4a91f65901c351b2eaf21687fdfb81e0b5e2b7f92eeb59a4bf968f26f24", "result_receipt_sha256": "5534ca423a5bece65a8c98089ea8bef555dfa04b6935191b685dd1d2e2e6778f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f59b4220f2e1a6b55af63813d8a4d2fb5038998861e1239534bbcc3c7ef9bf5b", "signed_final_ticket_count": 204, "signed_final_total_investment": 20400, "signed_final_settlement": {"invest": 20400, "refund": 0, "effective_invest": 20400, "payout": 13490, "pfs": 66.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T04:50:39.978623+00:00", "source_receipt_sha256": "7bd9d8ae9f608234b22806b1d5dbd58756299f74a8d2fd517fd2776ea753a3ef", "signed_final_at": "2026-12-29T04:50:56.643871+00:00", "delivered_ticket_sha256": "e9d03607d4bb168ce8d5371600b80e2586b0e3816195d957fe4121df2c24a0ec", "settled_ticket_sha256": "41d8a4a91f65901c351b2eaf21687fdfb81e0b5e2b7f92eeb59a4bf968f26f24", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 12, "HPI-L": 6}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 6, "second_pre_rank": 1, "third_pre_rank": 14, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 6, 5], "rescues": ["WINNER_ROLE_RESCUE", "ORDERED_PAIR_RESCUE"], "sup |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 8.7, "profit_loss": -5480, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 6, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 8.7, "tickets": 60, "payout": 520} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fc1fbabbef7860ef`／Learning State `2201f9d33aea`</sub>
