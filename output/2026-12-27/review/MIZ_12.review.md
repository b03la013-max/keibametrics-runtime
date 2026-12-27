# 2026-12-27 MIZ_12 詳細反省（自動・実購入なし）

- 公式着順：4-3-2-8-5（上位3頭 [4, 3, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 5／3着 3；W False・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_12.r2", "ticket_sha256": "b025b2abae9fde0a461f3754c691fb4a0079cb9eb79f01db1bff13e9f2723166", "frozen_at": "2026-12-27T16:22:29.391964+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 26130／損益 20130／PFS 435.5%
- 参照：{"final_receipt_sha256": "873ed7b80eebd0dd8f7d489d0075ad00fe853a7fc86af1571964db5c14237a72", "result_receipt_sha256": "af0c19722af4c0ac23bb7e9c64729737a8af316d9df0d3fd0df2857ba671b09c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "94216eecab8bfdb699edfb688226387b22edf2744cb12d9c9075712b3f78e76e", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 26130, "pfs": 167.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-27T07:24:37.335996+00:00", "source_receipt_sha256": "23f7a5bb1537f47fb944987406e359d6adc69c80fc3c4700d7c86abe84fdb8df", "signed_final_at": "2026-12-27T07:24:51.538838+00:00", "delivered_ticket_sha256": "22d4e2dc2cba3ac2f3025558259250fb4dc622e8c01e79dfc53481419e348353", "settled_ticket_sha256": "873ed7b80eebd0dd8f7d489d0075ad00fe853a7fc86af1571964db5c14237a72", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 3, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 3, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 435.5, "profit_loss": 20130, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fb9650dd71f1c7ce`／Learning State `20548798a65b`</sub>
