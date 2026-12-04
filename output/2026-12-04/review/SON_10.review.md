# 2026-12-04 SON_10 詳細反省（自動・実購入なし）

- 公式着順：2-8-3-5-7（上位3頭 [2, 8, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 3／3着 8；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_10.r2", "ticket_sha256": "cfb7fa6f4783bad82683115a4120aad94b965123a3e6048d59b770fd536535cc", "frozen_at": "2026-12-04T14:35:02.284229+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 25970／損益 19970／PFS 432.8%
- 参照：{"final_receipt_sha256": "5cbd8ca367389c11ad646ccad61d7727dc0e346120ee9797669d85e6379ef70f", "result_receipt_sha256": "9fbed292b3b9a2448b01b9806d205828f461e5dde812ab1b3c2faf47544c2eed", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d8565dde6e8e45ec52b8dfe57e712ab3bc359b058ad1a3cd6ecaac8f8ecb5bf3", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 25970, "pfs": 196.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T06:12:07.257547+00:00", "source_receipt_sha256": "25ca786360f57bc4d7b6ac32603ac0db356d9c5ba6dd466a4c78a44264d42139", "signed_final_at": "2026-12-04T06:12:19.162338+00:00", "delivered_ticket_sha256": "7d86764511668a8765149428e1f25a196e04be89156f72ac36330d77fffb400d", "settled_ticket_sha256": "5cbd8ca367389c11ad646ccad61d7727dc0e346120ee9797669d85e6379ef70f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 8, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 432.8, "profit_loss": 19970, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a506effef28520f8`／Learning State `763f7970a5d4`</sub>
