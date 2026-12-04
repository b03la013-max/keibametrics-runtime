# 2026-12-04 KSM_12 詳細反省（自動・実購入なし）

- 公式着順：7-8-1-6-5（上位3頭 [7, 8, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 330／損益 -370／PFS 47.1%
- 参照：{"revision": "KSM_12.r2", "ticket_sha256": "0c88793823e0f64f4fdb8a2555ccaf9c63096dd04bfddbb6637195440225e444", "frozen_at": "2026-12-04T15:35:15.472962+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1190／損益 -4810／PFS 19.8%
- 参照：{"final_receipt_sha256": "36743665f50386a8b4728028e710f5fc384563e3f007d595fe08380b6b53ed27", "result_receipt_sha256": "61a9e804e6a640237780d86e954e672e931d533c4befb23886446c80fe399f82", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9be34d9a9abe3ee9b6966e7cdff931b3e9364c4296ce8e5b8980ef599af06596", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 11590, "pfs": 87.8}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T07:11:31.453567+00:00", "source_receipt_sha256": "de11f699c263618542e97942bbc6282ac13d26405a785488e25389aeff0b4858", "signed_final_at": "2026-12-04T07:11:43.334043+00:00", "delivered_ticket_sha256": "956fb0f66734406e649de4f435e7b89aa0f963b5e1b879ef54d6932fe1e00228", "settled_ticket_sha256": "36743665f50386a8b4728028e710f5fc384563e3f007d595fe08380b6b53ed27"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 4, "SRI-L": 4, "T3I-L": 7, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（キセキタイム）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 8, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 19.8, "profit_loss": -4810, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 19.8, "tickets": 60, "payout": 1190} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `486146ee1098d2be`／Learning State `63ccb9c0249d`</sub>
