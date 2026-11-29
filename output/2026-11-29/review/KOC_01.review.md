# 2026-11-29 KOC_01 詳細反省（自動・実購入なし）

- 公式着順：6-1-5-4-3（上位3頭 [6, 1, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 1／2着 5／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 600／返還 0／払戻 0／損益 -600／PFS 0.0%
- 参照：{"revision": "KOC_01.r2", "ticket_sha256": "b792604dca55e50349029ccc51ba62dd857a6b6bd676e5c8507e50e573a19134", "frozen_at": "2026-11-29T14:10:11.192590+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 5／3着 2；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 5900／返還 0／払戻 0／損益 -5900／PFS 0.0%
- 参照：{"final_receipt_sha256": "39058ab723b6f92f7bdf8b3e674fac2d5b6048ed2acdc46e90ca4503b825c434", "result_receipt_sha256": "536fb656f7b6d44da906adedf6138f9eeac90bf7ec301465c0d4874a12f13821", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4b0769150e3e8564823a62eec2b076563af5829b99d2d3d61ab73eda74db4ffa", "signed_final_ticket_count": 48, "signed_final_total_investment": 4800, "signed_final_settlement": {"invest": 4800, "refund": 0, "effective_invest": 4800, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T05:47:02.997570+00:00", "source_receipt_sha256": "818c206908e59b1377324d14ee178d371f7609cde22652f39c446e8628a26371", "signed_final_at": "2026-11-29T05:47:11.658382+00:00", "delivered_ticket_sha256": "082444839b724e7a33d578f2ef7978375f25a646807c4735bb8e1cffcfa25cac", "settled_ticket_sha256": "39058ab723b6f92f7bdf8b3e674fac2d5b6048ed2acdc46e90ca4503b825c434"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.317} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 1, 5], "rescues": [], "supports": ["P3_ROLE_CONFIRMED", "ORDERED_PAIR |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -5900, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 59} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": ["PAPER ◎ was the winner", "HPI-L ranked the winner #1 | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.317} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `22428846d7dad09b`／Learning State `5adc6d414a63`</sub>
