# 2026-12-13 SAG_05 詳細反省（自動・実購入なし）

- 公式着順：3-11-7-10-4（上位3頭 [3, 11, 7]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 7／2着 5／3着 4；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_05.r2", "ticket_sha256": "10bb1b78a6404e3194784796d90a9aa2500811b6a812bcd7d9940ad1147c72be", "frozen_at": "2026-12-13T16:47:08.271434+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 6／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 7790／損益 4790／PFS 259.7%
- 参照：{"final_receipt_sha256": "5c866b636bbf8ab1a98c8353c123816e011dd6d763717333018faf0d58b178ce", "result_receipt_sha256": "05c5ff6a695dac393d5c41f71c9a272dfb3caaa2cc071e6e0032ecf25e188b0f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6d56657737e84433182a7bd9675e3d2ffc41ebb9a3875661c2dc4583989ac814", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 49000, "pfs": 314.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T07:54:15.226954+00:00", "source_receipt_sha256": "ab8401823eae51d84ea4f51cb51a06917f62e9dacc667f3be59f3959b2e7fd0c", "signed_final_at": "2026-12-13T07:54:29.343631+00:00", "delivered_ticket_sha256": "286b8b71f69cb279bbc1325866e0c81bdf3264a91a1b87348bf1c904dc8f1060", "settled_ticket_sha256": "5c866b636bbf8ab1a98c8353c123816e011dd6d763717333018faf0d58b178ce"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 7}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 6, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 11, 7], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 259.7, "profit_loss": 4790, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5c1eeb27d405e8e9`／Learning State `7d6494a25f63`</sub>
