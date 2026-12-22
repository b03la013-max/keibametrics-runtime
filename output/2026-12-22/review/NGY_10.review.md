# 2026-12-22 NGY_10 詳細反省（自動・実購入なし）

- 公式着順：10-5-1-7-8（上位3頭 [10, 5, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 1630／損益 930／PFS 232.9%
- 参照：{"revision": "NGY_10.r2", "ticket_sha256": "30404ce17642508ccd3567bc73d96043d02e8815766f4f21d42a6419399b7cdb", "frozen_at": "2026-12-22T18:56:23.462526+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1310／損益 -4690／PFS 21.8%
- 参照：{"final_receipt_sha256": "c7b6de73ab1c16c6a0f32021274d66e08798c10f754041f2d7206b3c84efedd6", "result_receipt_sha256": "b2b063dad9d3015dfc4f10e5208fb9791a2958f10cc017b3a6ac8027cc8a0406", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2d99c0a89ad7a47a956c02a2b80133c586f01584f5776689d8125450b54986f1", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 21510, "pfs": 137.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T10:06:48.794279+00:00", "source_receipt_sha256": "042fb0ce413f1aff237b18cfa961ec028da4df3bfd0ad99168f5ecafd1ebef8b", "signed_final_at": "2026-12-22T10:07:02.661247+00:00", "delivered_ticket_sha256": "56b5e90887b315190d18db75c7c5894ba6618ec8b08e678902cb58030efb5678", "settled_ticket_sha256": "c7b6de73ab1c16c6a0f32021274d66e08798c10f754041f2d7206b3c84efedd6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 5, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 21.8, "profit_loss": -4690, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 21.8, "tickets": 60, "payout": 1310} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `28a69b30b9fbac14`／Learning State `4cf204d7f78c`</sub>
