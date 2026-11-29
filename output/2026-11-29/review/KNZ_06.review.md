# 2026-11-29 KNZ_06 詳細反省（自動・実購入なし）

- 公式着順：6-3-7-5-2（上位3頭 [6, 3, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 6／3着 7；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_06.r2", "ticket_sha256": "1a526a1b771fc1d2eabc45b4b5d0ebea91b4f06ed62caee79c6a5f6aac65d85b", "frozen_at": "2026-11-29T15:55:19.947669+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 6880／損益 880／PFS 114.7%
- 参照：{"final_receipt_sha256": "70ac31a5cf6b18c4222c484bb030bc3d29270811d0f8644c451b663554b17e21", "result_receipt_sha256": "c0ff353106bb44833e4849ff7c348e65ce6dba6f2376df00450b2dc9ede5e36a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "99937fa781d2ac1c166821682a1ab5c7fb25514b06955faaba7a1cf54e402521", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 317130, "pfs": 2642.8}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T07:32:14.423628+00:00", "source_receipt_sha256": "a3e87a3a6a2f7d576f3efcbda2a2942f0c6f465804a7434196c2b1a03812e6f4", "signed_final_at": "2026-11-29T07:32:25.815915+00:00", "delivered_ticket_sha256": "63424ecf75e9fee6c9117862279aa0ff64cc9adc47d84047a34db6b24951d019", "settled_ticket_sha256": "70ac31a5cf6b18c4222c484bb030bc3d29270811d0f8644c451b663554b17e21"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 6, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 3, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "ORDERED_PAIR_CONFIRM |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | OK | {"pfs": 114.7, "profit_loss": 880, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d65043b0e91ed180`／Learning State `3b8f0f679420`</sub>
