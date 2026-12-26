# 2026-12-26 KOC_06 詳細反省（自動・実購入なし）

- 公式着順：8-2-7-10-6（上位3頭 [8, 2, 7]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 520／損益 -180／PFS 74.3%
- 参照：{"revision": "KOC_06.r2", "ticket_sha256": "6bf188a19b1ddb56ce0de4d996f46506c2e8a52678c8c1256d3b4fc87f4f3cde", "frozen_at": "2026-12-26T17:02:23.149339+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2620／損益 -3380／PFS 43.7%
- 参照：{"final_receipt_sha256": "8d2c5b82a0f1cd15a224a706160d3cab4fcc0dd68dc9a020f65d34b3d9dd3269", "result_receipt_sha256": "e38af2c32b4941b553c162e70e709bb0d687e0e44d06db56015946b6d3eddb27", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c974e284866d442e9c28805701b87c48b067c23738f5d4f92d00851dcfc9b4c7", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2620, "pfs": 19.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T08:04:36.986377+00:00", "source_receipt_sha256": "2eeeecc1bdd001d6d56ec477803add47fdeb3bca6fdb37c7e8b0e144bb55ce82", "signed_final_at": "2026-12-26T08:04:49.588058+00:00", "delivered_ticket_sha256": "2aa7fb2d37f22279a8371431cc1d809ec2d9a9a6f41e4e524fbcb63f9710ab60", "settled_ticket_sha256": "8d2c5b82a0f1cd15a224a706160d3cab4fcc0dd68dc9a020f65d34b3d9dd3269", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 2, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 43.7, "profit_loss": -3380, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 43.7, "tickets": 60, "payout": 2620} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5e7fb2824eafcad2`／Learning State `0a69b55ebd2c`</sub>
