# 2026-12-18 KAW_02 詳細反省（自動・実購入なし）

- 公式着順：5-2-10-3-1（上位3頭 [5, 2, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 9；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 140／損益 -560／PFS 20.0%
- 参照：{"revision": "KAW_02.r2", "ticket_sha256": "6e6f124f7ccd06b755872bf498705d4c5ccc835024b0358b2dcfdbd4519ffbc1", "frozen_at": "2026-12-18T14:37:26.845800+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1000／損益 -5000／PFS 16.7%
- 参照：{"final_receipt_sha256": "9cf78a71375cb9e437be7e3c25c791afc08585fd6600a305a22d817ad9690f65", "result_receipt_sha256": "d8f50c8cdecdef413e12ec9e4ba26180e1edf39a6f2d63fa889a6c7b07ec9392", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3cdc0fb707b6be75221248299516a27aac4ada503633c735e90346dc11f45e3c", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 9430, "pfs": 71.4}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T06:07:08.451291+00:00", "source_receipt_sha256": "a236dca7d839679e420d0b3ab5be58c8042b1ebb15e90e4f56bfb6466d25946a", "signed_final_at": "2026-12-18T06:07:20.885954+00:00", "delivered_ticket_sha256": "196cfc124de1993b79168f1fb25fd75f80683b73115cf1bd235a2769d60cdfb9", "settled_ticket_sha256": "9cf78a71375cb9e437be7e3c25c791afc08585fd6600a305a22d817ad9690f65"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 7, "TPI-L": 5, "SRI-L": 5, "T3I-L": 7, "HPI-L": 6}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 2, 10], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 16.7, "profit_loss": -5000, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 16.7, "tickets": 60, "payout": 1000} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `c1016d9f09ad7369`／Learning State `570717167aa8`</sub>
