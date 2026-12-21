# 2026-12-21 SAG_10 詳細反省（自動・実購入なし）

- 公式着順：9-1-2-6-10（上位3頭 [9, 1, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 540／損益 -160／PFS 77.1%
- 参照：{"revision": "SAG_10.r2", "ticket_sha256": "b07b57e4c801dc6a0a852dff856df9593656ebcc928732ba78809c9871e308c4", "frozen_at": "2026-12-21T19:01:23.851807+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 950／損益 -5050／PFS 15.8%
- 参照：{"final_receipt_sha256": "1637dad707ef86245c210bf760e0f462b4755dc12e883786a4e86d424f8c7e99", "result_receipt_sha256": "6de6d60bb0ca38aa5a8bc80fa9033156c94d1ab8181a84082afe95e7f8705d51", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "68189bb9828a5edadbafe569706eea5072b759330578b8f95abcb895603abcf0", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 950, "pfs": 6.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-21T10:05:54.103656+00:00", "source_receipt_sha256": "d29bd5d0c84ed05f92a0a96c088eaef0e81b2256c2944aedca2a01e555954cda", "signed_final_at": "2026-12-21T10:06:07.539343+00:00", "delivered_ticket_sha256": "95bcc313589496a7838ae3ffa374f3fe63bc7fb8520c7fc1d95081a0cd45043c", "settled_ticket_sha256": "1637dad707ef86245c210bf760e0f462b4755dc12e883786a4e86d424f8c7e99"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ヴィジュイイジャン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 1, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 15.8, "profit_loss": -5050, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 15.8, "tickets": 60, "payout": 950} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `281df3744adc2fa9`／Learning State `33a7b598cad4`</sub>
