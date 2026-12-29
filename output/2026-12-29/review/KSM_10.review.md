# 2026-12-29 KSM_10 詳細反省（自動・実購入なし）

- 公式着順：4-7-6-1-3（上位3頭 [4, 7, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 780／損益 80／PFS 111.4%
- 参照：{"revision": "KSM_10.r2", "ticket_sha256": "5ec0d4c6891e8354526c3af34a4be03e2f9f3f396b5fe00d5266427f9fa357d5", "frozen_at": "2026-12-29T14:53:28.813505+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2370／損益 -3630／PFS 39.5%
- 参照：{"final_receipt_sha256": "d8606b41d84da2dfc90b5ac141c7a726b9f2111dc26c78852f547848da6f4bf7", "result_receipt_sha256": "c1da5fba3bc093a9d7eb569543da5f5df9c89813e06e86c96db690bec9d61f00", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e8ab59be57cc878a691dfd0ae9460788c369e8dfe2109fcbf12ee8b663293023", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 2370, "pfs": 22.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T06:00:32.925480+00:00", "source_receipt_sha256": "34fcdd903d6e0aed34e1b9323c5043f5d3035ddf37d08ed4cfeeeda87ed3d4d4", "signed_final_at": "2026-12-29T06:00:41.763860+00:00", "delivered_ticket_sha256": "4b5a3c92b66d156ae0ed1ffa9b7ee01f50e409fe7748d38f2ea01988bd1f28ac", "settled_ticket_sha256": "d8606b41d84da2dfc90b5ac141c7a726b9f2111dc26c78852f547848da6f4bf7", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（リオサラ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 7, 6], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 39.5, "profit_loss": -3630, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 39.5, "tickets": 60, "payout": 2370} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `683ed0744ea66ed5`／Learning State `014537ed83b7`</sub>
