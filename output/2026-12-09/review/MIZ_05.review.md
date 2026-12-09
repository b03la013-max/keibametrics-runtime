# 2026-12-09 MIZ_05 詳細反省（自動・実購入なし）

- 公式着順：5-9-4-10-6（上位3頭 [5, 9, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 2／3着 4；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_05.r2", "ticket_sha256": "1409540849e486ac1174a15027932efa79f66c20139dcb056aa4becffa9deb7f", "frozen_at": "2026-12-09T12:05:08.308701+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 30240／損益 24240／PFS 504.0%
- 参照：{"final_receipt_sha256": "15887475f271b5705c78f0f95c9301020f258cc27d71e5597a0e5df5cf8b3a38", "result_receipt_sha256": "845f27ab16c2a0e03d430c362ac1f145d8e6b1040306b8c1e4bf078c29bab82e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3c2bce823aef6eaf5ef5d2c72603684caa6b4030bac76530a82c21e07ec4e783", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 30240, "pfs": 229.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T03:07:39.483093+00:00", "source_receipt_sha256": "dd74c8744c6d62511214a3a9f5ea209eae325f755b94a22b4bf8ca7989c49fbe", "signed_final_at": "2026-12-09T03:07:50.790810+00:00", "delivered_ticket_sha256": "ce242357dc1a36f6524724a6c528a89eecf2b3d2edae832b636bab1d90aafc9f", "settled_ticket_sha256": "15887475f271b5705c78f0f95c9301020f258cc27d71e5597a0e5df5cf8b3a38"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 5, "T3I-L": 5, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 9, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 504.0, "profit_loss": 24240, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c39a3bd73d5f1e00`／Learning State `d588d6624f98`</sub>
