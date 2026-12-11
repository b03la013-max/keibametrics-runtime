# 2026-12-11 FNB_02 詳細反省（自動・実購入なし）

- 公式着順：2-4-6-1-9（上位3頭 [2, 4, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 570／損益 -130／PFS 81.4%
- 参照：{"revision": "FNB_02.r2", "ticket_sha256": "1121371679437f297d0d3a9879848e5eac4f951bbbb9577e905097614fe27b37", "frozen_at": "2026-12-11T14:31:25.011664+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 190／損益 -2810／PFS 6.3%
- 参照：{"final_receipt_sha256": "fc560583d7bb0eec822b7b3e182de7b83e7fb3ece1d6d077d3958988f32772c4", "result_receipt_sha256": "3ef93bd0c2f288af8a3f8325f3e725154a10e9db9750ae40d37f41e6fbb96e9d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1ecf514a3f11896bc536306f610ca285e080e894ad1e370344414b2c619b13aa", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 950, "pfs": 7.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T05:32:13.294343+00:00", "source_receipt_sha256": "ebde4444a184fefa375be71729edb55e3773dc788f6a1dd5dcf8842d3a20ebc9", "signed_final_at": "2026-12-11T05:32:24.595858+00:00", "delivered_ticket_sha256": "080128010c59ba18064471df014c602c9ae11d39f4f0dfd7d6ecc3a89aaedeae", "settled_ticket_sha256": "fc560583d7bb0eec822b7b3e182de7b83e7fb3ece1d6d077d3958988f32772c4"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 2, "SRI-L": 3, "T3I-L": 5, "HPI-L": 8}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 4, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 6.3, "profit_loss": -2810, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 6.3, "tickets": 30, "payout": 190} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `b1a7ca9eb80cfca5`／Learning State `48c464da87b3`</sub>
