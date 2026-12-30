# 2026-12-30 OHI_06 詳細反省（自動・実購入なし）

- 公式着順：10-6-8-9-13（上位3頭 [10, 6, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 8／2着 6／3着 10；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "OHI_06.r2", "ticket_sha256": "636f59e0cadb4d31be4690acca2f6156e0b450ee0526424f6bdc50986f16e0cf", "frozen_at": "2026-12-30T13:12:20.009769+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 11／2着 1／3着 4；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1290／損益 -4710／PFS 21.5%
- 参照：{"final_receipt_sha256": "0747994249097909d5eb433c9c57d16ec1999c5fb7f1dce26c6afda30f2c6800", "result_receipt_sha256": "64ed33dbee8ae441fc172d5d13102b7f4e03832f2276a01fb2b3fe5f26764869", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ffb0557e1dfde9dc024565d2436e5d72db6ae95d6ecc39a024015c25e219b2ca", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 790, "pfs": 4.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T04:15:24.208825+00:00", "source_receipt_sha256": "b1926d98d3e7ba7938c5f1e17c18b1f8f21d17e3c5bda790417c1102a84694e6", "signed_final_at": "2026-12-30T04:15:34.554166+00:00", "delivered_ticket_sha256": "09cc961bb94cb0dd5830e1d233eaf0617393cf8b43dd33be734007cb6c758b9a", "settled_ticket_sha256": "0747994249097909d5eb433c9c57d16ec1999c5fb7f1dce26c6afda30f2c6800", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 11, "TPI-L": 10, "SRI-L": 11, "T3I-L": 12, "HPI-L": 3}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 11, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 6, 8], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 21.5, "profit_loss": -4710, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 11, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 21.5, "tickets": 60, "payout": 1290} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fc0607a2553586be`／Learning State `6cea16e1940a`</sub>
