# 2026-11-29 MIZ_11 詳細反省（自動・実購入なし）

- 公式着順：11-7-8-10-6（上位3頭 [11, 7, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 6／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_11.r2", "ticket_sha256": "cb565c1e8fae2c85bd3beefbc2d4f8865fcf93f16fd7b3567348e4742b388ba3", "frozen_at": "2026-11-29T16:45:12.909959+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 9120／損益 3120／PFS 152.0%
- 参照：{"final_receipt_sha256": "b3530cedfb6d8d2bf15f0f6f76f7b08b70a93dbd1d4a5b05762e31d94c82adc0", "result_receipt_sha256": "e13d2678b164c7eba26faa56151ff5451f9ff95cb7849b554817d495b29435d2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5b08d07b89cc850572dbbfe2ecdb06e57e9ebd46ebe8db1baf201d5b7ff2eaa3", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 43950, "pfs": 281.7}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T08:23:20.798669+00:00", "source_receipt_sha256": "61c768ec2dc642ff56c4b251213e90bf9f82987dd17baa0cfe6e7f867ef0f7d3", "signed_final_at": "2026-11-29T08:23:33.784355+00:00", "delivered_ticket_sha256": "efd40ef60579068f3e2a3c5ae6680bd4d91237623595f02555048c82d7992e75", "settled_ticket_sha256": "b3530cedfb6d8d2bf15f0f6f76f7b08b70a93dbd1d4a5b05762e31d94c82adc0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | OK | {"pfs": 152.0, "profit_loss": 3120, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e3c78a5807bb3d22`／Learning State `10584ef9f75b`</sub>
