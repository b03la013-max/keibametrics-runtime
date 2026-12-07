# 2026-12-07 NGY_05 詳細反省（自動・実購入なし）

- 公式着順：5-11-4-8-9（上位3頭 [5, 11, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 6；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_05.r2", "ticket_sha256": "eedd87f97a49a5c19fd2780295d7da1a9aa7af61268e8be97f7d203752678dd5", "frozen_at": "2026-12-07T15:51:31.134186+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 460／損益 -5540／PFS 7.7%
- 参照：{"final_receipt_sha256": "0549f9643e51dd3173c2e0fe0b28f69570b92ee8ff2896d3977e379292b7bffb", "result_receipt_sha256": "a249777bd75012b62b0f6497de706bcf158eb314774f41de9ed78f28e394dfed", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6ba4882e1a961ef1aa05502eff4a66160213ea256bc6cec158b0a83275358f38", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 4380, "pfs": 30.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T06:53:57.554398+00:00", "source_receipt_sha256": "3a3caac246b7fcfd76338c3f7a2e32e9e9b67691672747c290655b4f18741e36", "signed_final_at": "2026-12-07T06:54:09.779351+00:00", "delivered_ticket_sha256": "aab97cfe8f43d5ed750289e54337433fc5f168dbe4916a176a98e0b79b060242", "settled_ticket_sha256": "0549f9643e51dd3173c2e0fe0b28f69570b92ee8ff2896d3977e379292b7bffb"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補6頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 11, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 7.7, "profit_loss": -5540, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 7.7, "tickets": 60, "payout": 460} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `11278a99401ff264`／Learning State `41226e723090`</sub>
