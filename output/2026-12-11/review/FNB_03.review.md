# 2026-12-11 FNB_03 詳細反省（自動・実購入なし）

- 公式着順：4-1-6-8-5（上位3頭 [4, 1, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 410／損益 -290／PFS 58.6%
- 参照：{"revision": "FNB_03.r2", "ticket_sha256": "08218483da0380b69eee9310d9fbb6102e0b571f04a4239d7d501d1d85b74f67", "frozen_at": "2026-12-11T15:02:04.082477+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 10670／損益 7670／PFS 355.7%
- 参照：{"final_receipt_sha256": "0e155fc2a06ac387327d28392a2c20b5345209a610556ddaa80209c0a5887ab4", "result_receipt_sha256": "b66d86e32c3f82c88954a133ab49dddb007e1cc2f80e7a0d31dfe8a8143bf904", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6ad272ed1929637b96c2095cca176d15a5ea72f4c50fe61dd5dff86952e35ecf", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 10670, "pfs": 101.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T06:05:11.682297+00:00", "source_receipt_sha256": "e60834c0d03f93e9b52a171dd3b3d8ac511769b2727891f6a5a4db04a7765004", "signed_final_at": "2026-12-11T06:05:22.847857+00:00", "delivered_ticket_sha256": "bae4b98cf541102c9cd37a0a31cc215af785128eb59b346bc5a8107a9f772c44", "settled_ticket_sha256": "0e155fc2a06ac387327d28392a2c20b5345209a610556ddaa80209c0a5887ab4"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 5, "T3I-L": 7, "HPI-L": 5}, "ruled_neutral_share": 0.246} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（パワーマウンテン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 1, 6], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 355.7, "profit_loss": 7670, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.246} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `2c1aeba8027ca33d`／Learning State `96c62f35f238`</sub>
