# 2026-12-09 NGY_04 詳細反省（自動・実購入なし）

- 公式着順：10-4-3-5-11（上位3頭 [10, 4, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 6／3着 7；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_04.r2", "ticket_sha256": "597004ae6ae6d12b88971b98e165a6cbd5703b00bf2e63cfd3f8f80afabb0e63", "frozen_at": "2026-12-09T15:17:17.146122+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 730／損益 -5270／PFS 12.2%
- 参照：{"final_receipt_sha256": "18689df97d045908b1f17504e6aacc481c7dc5297e4a4ace28cbd9e8924e2af0", "result_receipt_sha256": "3a72a53bd7ee55c507989fd70f9e0a8c008e63ca26111c93ac650644819e4b38", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9d04101c2d2c674734412240c1bf1a07063f339efd835aa8ecd6d91156f24551", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 10380, "pfs": 72.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T06:20:26.399439+00:00", "source_receipt_sha256": "65a934178af8c2df108b701fc3e5721b1ad14c0c76e70a4ae4e7b85e5221ca87", "signed_final_at": "2026-12-09T06:20:38.652029+00:00", "delivered_ticket_sha256": "270335e0045e8700c09fb0282102186aab75e3937cef8acec6bdc23a76806329", "settled_ticket_sha256": "18689df97d045908b1f17504e6aacc481c7dc5297e4a4ace28cbd9e8924e2af0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 3, "SRI-L": 1, "T3I-L": 5, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（シャンクスレガシー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 4, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 12.2, "profit_loss": -5270, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 12.2, "tickets": 60, "payout": 730} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b726b2171add8ca4`／Learning State `0e0ac1385b78`</sub>
