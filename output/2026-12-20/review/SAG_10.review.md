# 2026-12-20 SAG_10 詳細反省（自動・実購入なし）

- 公式着順：2-11-8-6-5（上位3頭 [2, 11, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 7／2着 2／3着 10；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "SAG_10.r2", "ticket_sha256": "525091d7aa02fb272fd7c0e302a0fff035786c7b2d2868330416ca781e44267e", "frozen_at": "2026-12-20T19:27:03.181740+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 10；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1090／損益 -4910／PFS 18.2%
- 参照：{"final_receipt_sha256": "80d538dbf23f1778cb4a66a0b9eeb56fec552e29ed7f1af495a68be52d85a001", "result_receipt_sha256": "ba865745f58a9f5b8bfe6198e8a3e10c38053eb9355e19f3753218268c26d51f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "90ff81a97443d04b5c3cfaa08e448b13c49a5e63a18bb025559d2153fff3730e", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 13040, "pfs": 90.6}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T11:02:09.017858+00:00", "source_receipt_sha256": "a52ada062d93a359868b74a6cbc2650caababe30fb9f821fecc3b7472d6c3cfb", "signed_final_at": "2026-12-20T11:02:25.991258+00:00", "delivered_ticket_sha256": "03b4c11db9f88daa1f641ec71f2511ceb1e14679f86a25ba117ae94e07b773af", "settled_ticket_sha256": "80d538dbf23f1778cb4a66a0b9eeb56fec552e29ed7f1af495a68be52d85a001"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 11, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 18.2, "profit_loss": -4910, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 18.2, "tickets": 60, "payout": 1090} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `69f8914a6ef829e6`／Learning State `52dfc3ec4e6e`</sub>
