# 2026-12-21 MIZ_03 詳細反省（自動・実購入なし）

- 公式着順：10-6-1-11-7（上位3頭 [10, 6, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 4／3着 9；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_03.r2", "ticket_sha256": "bf4909d3e8e66a91c1a61c0bf1105a0140f80518a6da580b82b3d458ec2683a2", "frozen_at": "2026-12-21T10:57:34.099275+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 11；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1710／損益 -4290／PFS 28.5%
- 参照：{"final_receipt_sha256": "514dc605d2550dbe3a8cadc6f99a80a7867c296ff6f674f50ffa07d278cbb4d6", "result_receipt_sha256": "f6aa50fdde6ff540166cb81cb07c436d40ce49890c51fc038f641e29203e52c2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "926a0d3ede0dc3f3c0768cf826399ea1f810339865f1852c7892a8ac5b16ceaf", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 7170, "pfs": 46.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T02:27:09.639475+00:00", "source_receipt_sha256": "e0d96765582f122ec63780d9dd330385f0c2554b7ef5e148f8ecca3383d00d14", "signed_final_at": "2026-12-21T02:27:23.803147+00:00", "delivered_ticket_sha256": "377a80fa2cb8e3cc071ea4296964f4e85f2cee50827ae74a349968c13beb11ef", "settled_ticket_sha256": "514dc605d2550dbe3a8cadc6f99a80a7867c296ff6f674f50ffa07d278cbb4d6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（トゥーナスタディ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 11, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 6, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 28.5, "profit_loss": -4290, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 28.5, "tickets": 60, "payout": 1710} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `38b47e75c517612f`／Learning State `55651b71b72f`</sub>
