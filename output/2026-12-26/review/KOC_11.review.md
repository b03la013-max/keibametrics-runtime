# 2026-12-26 KOC_11 詳細反省（自動・実購入なし）

- 公式着順：10-11-9-3-2（上位3頭 [10, 11, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 10；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 800／返還 0／払戻 1450／損益 650／PFS 181.2%
- 参照：{"revision": "KOC_11.r2", "ticket_sha256": "5d7e00d46ec61a4a60107434cb26d219a2538a831498e493a94b2f47d9ef391e", "frozen_at": "2026-12-26T19:42:21.754039+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 10；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2140／損益 -3860／PFS 35.7%
- 参照：{"final_receipt_sha256": "9c4320fa22ce6a9653e136408f5d0d75de264a50cfc23a846a33da7fb879790b", "result_receipt_sha256": "5cbfa301ae9bd2c41028c57c04e61551f14cce972e76dfdebcfea379e3441fd2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b9fa4172257bd7a68324e3213e96479df9c91e47e81761531fec1ed001fe40dc", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2140, "pfs": 14.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T10:52:28.923018+00:00", "source_receipt_sha256": "9a6a5a0f5fbeaccaab7dc6335ce949a76b03d8eef838ce7bc8dcb4c4cf8b3517", "signed_final_at": "2026-12-26T10:52:44.408389+00:00", "delivered_ticket_sha256": "cdb4c610b7bb0849bb319098fdb29aa98d3d5d497ef44a098ae92825fd527627", "settled_ticket_sha256": "9c4320fa22ce6a9653e136408f5d0d75de264a50cfc23a846a33da7fb879790b", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [5]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 4, "SRI-L": 7, "T3I-L": 9, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 11, 9], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PA |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 35.7, "profit_loss": -3860, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 35.7, "tickets": 60, "payout": 2140} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d67c0df832306481`／Learning State `7a161113e98b`</sub>
