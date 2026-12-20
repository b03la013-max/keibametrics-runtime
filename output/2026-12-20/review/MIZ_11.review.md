# 2026-12-20 MIZ_11 詳細反省（自動・実購入なし）

- 公式着順：3-10-11-5-9（上位3頭 [3, 10, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 5／3着 11；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 1600／返還 0／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"revision": "MIZ_11.r2", "ticket_sha256": "e3f55e66d78762aced82463fd4866f7f5e1bec0f3f3c9f3828b6883c9c654b78", "frozen_at": "2026-12-20T15:46:07.664611+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 11；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 3760／損益 -2240／PFS 62.7%
- 参照：{"final_receipt_sha256": "3eb02da899253cc93f96781d0c66e40a53ce32ff042b33490c70a4a954dec39e", "result_receipt_sha256": "965ca9463cec09916a4c120ce730e8a627f3a609a7fdc1b087aaa620294c940f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2f5f3120da17f11751c52ab32cab5315523ba21dc5ef542d3b540a8c31df450a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 16690, "pfs": 115.9}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T07:21:10.850913+00:00", "source_receipt_sha256": "03f07a72e3a78cdc4fb33d0fc25fa0f1a6a06485c8bec17320ed1650a528b8ed", "signed_final_at": "2026-12-20T07:21:22.716291+00:00", "delivered_ticket_sha256": "fdb87651882e1a87f2b68a6a40dc83bc4eda6e3544f167b72669fab5d39065a9", "settled_ticket_sha256": "3eb02da899253cc93f96781d0c66e40a53ce32ff042b33490c70a4a954dec39e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 11, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 10, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED"], "misse |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 62.7, "profit_loss": -2240, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 62.7, "tickets": 60, "payout": 3760} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ae3f43c23151a372`／Learning State `65b07ff5f0f5`</sub>
