# 2026-12-31 SON_03 詳細反省（自動・実購入なし）

- 公式着順：10-7-9-1-4（上位3頭 [10, 7, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 5／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_03.r2", "ticket_sha256": "20352c1fc8a5bc8f12fa627f5a86e64f987b154355e685df55ed29b4e34e0aad", "frozen_at": "2026-12-31T10:57:26.529521+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1010／損益 -4990／PFS 16.8%
- 参照：{"final_receipt_sha256": "bb78db0853c02267118ee2f2ba37238cef82f45cf49a658e95b9bd268fdb6a40", "result_receipt_sha256": "d30e2eba1d9150ee44fa0256100663f0a1e76e956149f15201a8d6b26e6edbea", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "511d8e0e77e64138c6aa4d8672fde306c9d40c1cc256902c3965b8fbfc529ba0", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 14170, "pfs": 107.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T01:59:07.474919+00:00", "source_receipt_sha256": "3e6876c7200d183fb471fd1090aa005db75097f3d00b6404b73705eb69c18479", "signed_final_at": "2026-12-31T01:59:15.866605+00:00", "delivered_ticket_sha256": "c2a975a682c81cd8953fa427de07bdf9c8798520f48fc6bce767aad677061e4a", "settled_ticket_sha256": "bb78db0853c02267118ee2f2ba37238cef82f45cf49a658e95b9bd268fdb6a40", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 2, "SRI-L": 3, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 7, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 16.8, "profit_loss": -4990, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 16.8, "tickets": 60, "payout": 1010} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e976fb10ee074673`／Learning State `f7f88f070c20`</sub>
