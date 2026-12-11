# 2026-12-11 FNB_04 詳細反省（自動・実購入なし）

- 公式着順：7-1-3-5-9（上位3頭 [7, 1, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 9／2着 5／3着 7；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 1000／返還 0／払戻 0／損益 -1000／PFS 0.0%
- 参照：{"revision": "FNB_04.r2", "ticket_sha256": "e07b2a37035a98159b839328f4b0361dedf1ea9fd888e1735b5213560d7ec6d2", "frozen_at": "2026-12-11T15:36:16.419472+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 9／3着 1；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "edb39dd913aeeb1ac9ecc332ae00fa3375933e3fc28c9f5dd83a1b807d8bd4d3", "result_receipt_sha256": "5514626166f5aaef82b4d66befeccd656ba7eca9ef92af6aca7c02783e1b38af", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "25d71469233d7e22dc7f632d3571eb2099723c32f2c6c92522533fd0c408d66b", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T06:39:24.708792+00:00", "source_receipt_sha256": "63e4260996dc543e92e447aff337e4881de13a3de9d7959e6618bf50fc084fab", "signed_final_at": "2026-12-11T06:39:36.022056+00:00", "delivered_ticket_sha256": "33b2bc644c6c981a9c8accd08ee450247cf1e7f700ec25be2d5f5c96c0067bdf", "settled_ticket_sha256": "edb39dd913aeeb1ac9ecc332ae00fa3375933e3fc28c9f5dd83a1b807d8bd4d3"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 5, "SRI-L": 4, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 9, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 1, 3], "rescues": ["P2_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFIRMED |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `f9a250a2bf47ca47`／Learning State `93be0dd0bea2`</sub>
