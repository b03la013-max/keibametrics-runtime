# 2026-12-17 KAW_10 詳細反省（自動・実購入なし）

- 公式着順：4-9-6-1-7（上位3頭 [4, 9, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 3／2着 4／3着 10；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_10.r2", "ticket_sha256": "f1dc5da0ce28fa41248fa09626885a58bad3843299037600f1c61074b0fa5bc6", "frozen_at": "2026-12-17T18:46:32.988453+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 8／3着 9；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "caedcdd8223b750372a2501e178859febfe2d85855a6268b58a90b866fe1861a", "result_receipt_sha256": "e0db8b925e9c80317cc92d630ff9370f6f28dedf961b6512ad6cb072407239cc", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d7158d5c05f1a6a25d3f05f4440e226677f38c5b9c6cdea02bfcb3fbeb38c4d1", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T10:22:09.540695+00:00", "source_receipt_sha256": "2e62996d278547a6a170220589b378131205fd13cfcaa049d1cd456ba02e526e", "signed_final_at": "2026-12-17T10:22:33.473808+00:00", "delivered_ticket_sha256": "f4e8e240ffb5d243d71efd5b04bc8aa29d995acd2c3e09b613a5ff2f018481b3", "settled_ticket_sha256": "caedcdd8223b750372a2501e178859febfe2d85855a6268b58a90b866fe1861a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.006} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 8, "third_pre_rank": 9, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 9, 6], "rescues": ["WINNER_ROLE_RESCUE"], "supports": ["ORDERED_PAIR_ |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": ["HPI-L ranked the winner #1"]} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `054c37445e8c1496`／Learning State `6e054e747bc9`</sub>
