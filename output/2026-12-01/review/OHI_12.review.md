# 2026-12-01 OHI_12 詳細反省（自動・実購入なし）

- 公式着順：1-6-10-12-5（上位3頭 [1, 6, 10]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 5／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_12.r2", "ticket_sha256": "49bdcb501f0e033283bbd558faf5dc6f928ab5966132477262b6de6083c65e0e", "frozen_at": "2026-12-01T20:05:03.022276+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6050／損益 50／PFS 100.8%
- 参照：{"final_receipt_sha256": "b9d612cd95c8076c164fe022c54116f9753d794ba70621159febbc22edd5ccab", "result_receipt_sha256": "ce9b1574039670e4db7dc5cb8bd432d1910c4874f8d35de9b85de8b80db0227a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "39418f8c48987c77a2917e9d4a55fc5cb099397c79e83aeb02a9e4eb2667ed48", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 6050, "pfs": 42.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T11:41:06.864397+00:00", "source_receipt_sha256": "2774726bc0c9af29a5374e7f683fc0495884d595d2be4cb72e9660118d49d559", "signed_final_at": "2026-12-01T11:41:20.777925+00:00", "delivered_ticket_sha256": "1a2a67e980be68e4d95a7a98abd8b81351914b5f2b32dbadbeb1d62cde077c64", "settled_ticket_sha256": "b9d612cd95c8076c164fe022c54116f9753d794ba70621159febbc22edd5ccab"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 7, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 6, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 100.8, "profit_loss": 50, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d52b6d325d65f3f5`／Learning State `9f4010864e17`</sub>
