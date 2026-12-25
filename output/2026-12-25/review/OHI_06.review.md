# 2026-12-25 OHI_06 詳細反省（自動・実購入なし）

- 公式着順：7-6-8-3-9（上位3頭 [7, 6, 8]）
- 距離帯：LONG(>2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 370／損益 -330／PFS 52.9%
- 参照：{"revision": "OHI_06.r2", "ticket_sha256": "a9c6d49a71ae74bce94a8f503a132fb22ba399413f13c4979426c99b55ce3c86", "frozen_at": "2026-12-25T17:07:21.767091+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 900／損益 -2100／PFS 30.0%
- 参照：{"final_receipt_sha256": "59809471c7cc7e2637ba120fa664ba00612003ef279902759f4a557135de835d", "result_receipt_sha256": "8d9203de9b9a0c58626d8faa8ae95acfdd0706e0bcdc598d9612187896d80f0c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "59ee92e3ed7b410b95a6537e6b0c3703764fa8e2d224a6c971c9975acefc4d15", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 6290, "pfs": 52.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T08:09:02.472397+00:00", "source_receipt_sha256": "812ac6afcd560b6a0f5b65b807552bc9ae7ebc7a397640ed2021cd3ed1c02367", "signed_final_at": "2026-12-25T08:09:14.553975+00:00", "delivered_ticket_sha256": "15022bbf08968630a3988372017f4550778bf3e7272f0a50bd5ee168f16539b3", "settled_ticket_sha256": "59809471c7cc7e2637ba120fa664ba00612003ef279902759f4a557135de835d", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（グリスタン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 6, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 30.0, "profit_loss": -2100, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 30.0, "tickets": 30, "payout": 900} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `700216f97253256f`／Learning State `56f0a3c2c90d`</sub>
