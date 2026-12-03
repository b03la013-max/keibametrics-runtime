# 2026-12-03 OHI_12 詳細反省（自動・実購入なし）

- 公式着順：4-12-8-13-9（上位3頭 [4, 12, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 11／3着 13；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_12.r2", "ticket_sha256": "af7fea78caeaabae8306075331ded6ea1fa8c861c7729fe4a5428b25022c41d3", "frozen_at": "2026-12-03T20:05:04.549580+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 13；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1730／損益 -4270／PFS 28.8%
- 参照：{"final_receipt_sha256": "6d1d534a565e5a2db5afaaa2da64cea5439904beec293eb2f9b5d9c1eccd3f69", "result_receipt_sha256": "794b9af6090605736d1e066e862190c5c0321fedd9f4564302c4ac7426234039", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9c5f35efb1949cf2532856198df471113fb4f94d4cd04a96cfe4df91cb934395", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 10500, "pfs": 58.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T11:41:08.296158+00:00", "source_receipt_sha256": "05637d43e9e111d7ffdc3437d1fda826d8c7c09586802fbea6769254a0c06676", "signed_final_at": "2026-12-03T11:41:26.613107+00:00", "delivered_ticket_sha256": "bc68510a48735155e7591904ccf1c2f28992c5ede883ece0e4be0216d9417d7d", "settled_ticket_sha256": "6d1d534a565e5a2db5afaaa2da64cea5439904beec293eb2f9b5d9c1eccd3f69"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 13, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 12, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 28.8, "profit_loss": -4270, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 28.8, "tickets": 60, "payout": 1730} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `de702bc802fbb786`／Learning State `a48f4f7e2e34`</sub>
