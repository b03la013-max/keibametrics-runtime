# 2026-12-02 KSM_01 詳細反省（自動・実購入なし）

- 公式着順：8-4-1-6-3（上位3頭 [8, 4, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 5／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 230／損益 -470／PFS 32.9%
- 参照：{"revision": "KSM_01.r2", "ticket_sha256": "c327729f574a30e137a5cfb0715d863e439b6a9a8851b59f8a3f322432d2a106", "frozen_at": "2026-12-02T09:45:28.441598+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4460／損益 -1540／PFS 74.3%
- 参照：{"final_receipt_sha256": "a66d84fecc0c383610309cc96490e034651bd4d5c3a6f1fe8cd97694808bf7a5", "result_receipt_sha256": "04698b659acc0e0cca4ae95e835565573c22315eece656227fc35a9e4e979213", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "81a1054d1cb0f0f87eada63f11a95f3a08cdca9874af49648c87e79551942c80", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 4460, "pfs": 49.6}, "effective_revision": "REVISION_2", "source_at": "2026-12-02T01:20:04.971134+00:00", "source_receipt_sha256": "16b2bceab7371a8cce1dae18c65ef6ac0b96f8816f831ebf9d4c9bebc5d31039", "signed_final_at": "2026-12-02T01:20:14.984506+00:00", "delivered_ticket_sha256": "59791110ede0088be1f2421f676c6f42eaa2459447d74c570e03caf1be003a9f", "settled_ticket_sha256": "a66d84fecc0c383610309cc96490e034651bd4d5c3a6f1fe8cd97694808bf7a5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 3, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.138} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 4, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 74.3, "profit_loss": -1540, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 74.3, "tickets": 60, "payout": 4460} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e56fff4d5088dd87`／Learning State `8476125eabe1`</sub>
