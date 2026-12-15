# 2026-12-15 MIZ_09 詳細反省（自動・実購入なし）

- 公式着順：6-2-8-4-3（上位3頭 [6, 2, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 5／2着 6／3着 10；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_09.r2", "ticket_sha256": "243a4c0b690b24635d1150bd94cd329e96f7587f50ddaa35d9ec4799a0e1eacc", "frozen_at": "2026-12-15T14:31:34.434250+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 9；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 4010／損益 1010／PFS 133.7%
- 参照：{"final_receipt_sha256": "5ab5e3c95aa4f8b2aee6a012ff4c6dbb733af759fbe134bc3e64374fc1513145", "result_receipt_sha256": "b05e52657e5c13ed14a60c9e9ca75ca602a455f6b5ebc194c274860bc023c265", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "78421d116adf4a4631bf86f17beadd18d6e72c65212cf121404f95eebd83b6e5", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 97890, "pfs": 741.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T05:34:47.776956+00:00", "source_receipt_sha256": "33348d6d60589fa5e712be5d08238ac129aa3785b36c5e308defa33dd9be8309", "signed_final_at": "2026-12-15T05:34:57.444450+00:00", "delivered_ticket_sha256": "4872199bff787f3d49d42fc85351072eb1a9945f05041fd9dd1a4717e1e85038", "settled_ticket_sha256": "5ab5e3c95aa4f8b2aee6a012ff4c6dbb733af759fbe134bc3e64374fc1513145"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 2, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "ORDERED_PAIR_CONFIRM |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 133.7, "profit_loss": 1010, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `77a57eaee9a2ab10`／Learning State `e7dd450faf7e`</sub>
