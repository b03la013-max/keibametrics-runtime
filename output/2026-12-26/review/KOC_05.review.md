# 2026-12-26 KOC_05 詳細反省（自動・実購入なし）

- 公式着順：10-1-4-6-2（上位3頭 [10, 1, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 4／3着 7；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_05.r2", "ticket_sha256": "2b06adef1bbbd8e52e0cf1e35985353c1c543d730624f4d1c3e08d0a5f8002dc", "frozen_at": "2026-12-26T16:39:59.519148+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 9；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 6630／損益 630／PFS 110.5%
- 参照：{"final_receipt_sha256": "e88d21436e3b6ec2759f06b34f4133f55f4a303770606c130d80b7434fa5fa1f", "result_receipt_sha256": "da9aac5d5d6b82c8d6587caf6a93e5f628d9987263e3853b0b17f92e92b37e3b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "69632722afa92445c5c3f01bb7e68b9f3385e0082df478992824cb52d891b101", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 118910, "pfs": 762.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T07:53:08.192857+00:00", "source_receipt_sha256": "03625f657febb35d94befece9a754b56ae111ca93c9e87e52c8d73854537cc43", "signed_final_at": "2026-12-26T07:53:19.317671+00:00", "delivered_ticket_sha256": "a7bc1511f2eabc4681aafa4d895e9b0c25558c9760e5b10cce2ec0671ae4c263", "settled_ticket_sha256": "e88d21436e3b6ec2759f06b34f4133f55f4a303770606c130d80b7434fa5fa1f", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 5, "SRI-L": 1, "T3I-L": 8, "HPI-L": 6}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 1, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 110.5, "profit_loss": 630, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e1d99ba1ac9eec22`／Learning State `a10a43d6c29e`</sub>
