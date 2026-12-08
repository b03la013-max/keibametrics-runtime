# 2026-12-08 NGY_06 詳細反省（自動・実購入なし）

- 公式着順：6-9-8-3-1（上位3頭 [6, 9, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1780／損益 180／PFS 111.2%
- 参照：{"revision": "NGY_06.r2", "ticket_sha256": "fcb482776c4dc73be80d1b9953703502f2cf44f27e1325ba12725760c4493e03", "frozen_at": "2026-12-08T16:24:36.876550+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1440／損益 -4560／PFS 24.0%
- 参照：{"final_receipt_sha256": "e87d1cb01f3b5dfeedb931676ccf398bba8c6fd06539bfabb16242acd7a989aa", "result_receipt_sha256": "af7aff9cdc2a90831204173f0a3cc5988fde262256314efe00d45b0a6bba6349", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7061010cf9c2b92e11e3b97989365e4f1c8e87acf9e8842ffadda4b3660ca18f", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 1440, "pfs": 10.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T07:29:27.952371+00:00", "source_receipt_sha256": "382a9dec06b95ddfe0a3df56b4bef34b9e001990b8fd1bf99fe4f0b74c16462a", "signed_final_at": "2026-12-08T07:29:39.799170+00:00", "delivered_ticket_sha256": "060544ff8e90369ebf4bdb49376f918c77fbf11634ed533b952964380fbac937", "settled_ticket_sha256": "e87d1cb01f3b5dfeedb931676ccf398bba8c6fd06539bfabb16242acd7a989aa"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ノブエイト）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 9, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 24.0, "profit_loss": -4560, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 24.0, "tickets": 60, "payout": 1440} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4519b59c3df743ef`／Learning State `8c09936783cb`</sub>
