# 2026-12-15 KNZ_08 詳細反省（自動・実購入なし）

- 公式着順：2-3-4-8-9（上位3頭 [2, 3, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 4／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "KNZ_08.r2", "ticket_sha256": "3ae7a4fe02230faca429db85939686fa3605cb7455c753802675499a4ea9eaff", "frozen_at": "2026-12-15T17:36:06.651322+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1230／損益 -1770／PFS 41.0%
- 参照：{"final_receipt_sha256": "bcb7aa4c5a3463d58010c6ba5731624b592f54fa76a7bac1c830ce46566c47d5", "result_receipt_sha256": "8a7f4afe392cf8eb0553667da49d143e27b3af99671104a69ed047eecf0bef5f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7eeb211ca9e1a2c78853143882a0dfcba4f0dc09283d0fe037754912c468ed87", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 10550, "pfs": 87.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T08:39:16.710759+00:00", "source_receipt_sha256": "58ba8461c967f4eeee1668a96571a0d74175bf2339baae90e21cf1b91a0f7cb9", "signed_final_at": "2026-12-15T08:39:28.736973+00:00", "delivered_ticket_sha256": "1e3706414206ee79e098d5daa21ee2041c588dc488cbc2f91fcf9189a8cd34c1", "settled_ticket_sha256": "bcb7aa4c5a3463d58010c6ba5731624b592f54fa76a7bac1c830ce46566c47d5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ウレシイゴサン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 3, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 41.0, "profit_loss": -1770, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 41.0, "tickets": 30, "payout": 1230} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `dd06d72dd5dded9e`／Learning State `a47099ab9248`</sub>
