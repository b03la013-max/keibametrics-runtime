# 2026-12-25 NGY_03 詳細反省（自動・実購入なし）

- 公式着順：7-8-6-5-3（上位3頭 [7, 8, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_03.r2", "ticket_sha256": "1a83f6853641d58794d310d2f9f7f866be1466232ba7c8a8e79f665f9280c2f9", "frozen_at": "2026-12-25T12:48:23.965193+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1820／損益 -1180／PFS 60.7%
- 参照：{"final_receipt_sha256": "28cec1752153976d2f665369e58f5356d8d54c9e42dd90a02f5125bc2450fae1", "result_receipt_sha256": "96625543fabb6e454e3f7c9df7a519b5861a96f731a5d15ec3daabf198c6a480", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c0be9a87648becc5c9a0ea8f28aa4eb1dbc6c899177449fa3b94961b9a67abc4", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 9240, "pfs": 88.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T03:50:36.321734+00:00", "source_receipt_sha256": "08f8f4749a225198771b2487b0741395f4a809efa59ae49a6bb35ff864a61b2b", "signed_final_at": "2026-12-25T03:50:45.231940+00:00", "delivered_ticket_sha256": "722da15051238deef722e145cecaf15548011936f23e60f2c14e34b36692d5f4", "settled_ticket_sha256": "28cec1752153976d2f665369e58f5356d8d54c9e42dd90a02f5125bc2450fae1", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 8, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 60.7, "profit_loss": -1180, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 60.7, "tickets": 30, "payout": 1820} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `de727bf3c5ccc999`／Learning State `a99376ef7ef2`</sub>
