# 2026-12-26 SAG_10 詳細反省（自動・実購入なし）

- 公式着順：4-7-2-5-8（上位3頭 [4, 7, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 5／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_10.r2", "ticket_sha256": "faad4188462fd5a56a884fa08a58023c9e15c0c2fc561f0090930200161a669d", "frozen_at": "2026-12-26T18:57:25.397880+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 7030／損益 1030／PFS 117.2%
- 参照：{"final_receipt_sha256": "26b6fdba2e2cb25784b09989675706d9cf7defc5e28b9f56066e4d4d3b641b6d", "result_receipt_sha256": "8d6856fd54afca4cc32a1d9eb3b1c6e49f368d0286e7a68e48abb72622cae7d9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a47480cba6d241f65b51477a2466ac0b9f5f11ef1fbd4b793167fc6b40d7ecd6", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 7030, "pfs": 67.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T10:00:39.773982+00:00", "source_receipt_sha256": "9c6407896e71748663f70bc8d6231ecdeb11e5a6ab462317cd65344e75fa59a0", "signed_final_at": "2026-12-26T10:00:57.315983+00:00", "delivered_ticket_sha256": "90fa56fd658fbf871ff9bd0e4e97486862b22ee13b3afae75856e7d62f61a13e", "settled_ticket_sha256": "26b6fdba2e2cb25784b09989675706d9cf7defc5e28b9f56066e4d4d3b641b6d", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 7, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 117.2, "profit_loss": 1030, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `49acbe6c7df30c38`／Learning State `8ebef6179dff`</sub>
