# 2026-12-11 NGY_10 詳細反省（自動・実購入なし）

- 公式着順：4-5-9-2-1（上位3頭 [4, 5, 9]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 8；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_10.r2", "ticket_sha256": "a2d36ccc8e70e599695670fedad3bc9c6d547a8d0ad5d849bb3330d359fd1ba1", "frozen_at": "2026-12-11T16:48:01.048636+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 370／損益 -2630／PFS 12.3%
- 参照：{"final_receipt_sha256": "1a8178a29067bcc76e0f98e53c2edc1590b59a9b81ac39491d523af0528a2206", "result_receipt_sha256": "3afc03bf63afd269d2f150d541a58351c2d5dc2d4bcac31b2293cc77104da60b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e03b32b362b8e3a3e408d1a6ce7e922780c5ea357e30dc92b2a2aed801aed1e4", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 3000, "pfs": 20.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T07:51:11.976318+00:00", "source_receipt_sha256": "ffcdbe9c4585651a2fd6063907f64d154b28eb424e934936ab0262b819c4422d", "signed_final_at": "2026-12-11T07:51:24.720176+00:00", "delivered_ticket_sha256": "2ea68ea905677e60740191de57f148a80bb1b2eb5579a45c5e70efdbccff4317", "settled_ticket_sha256": "1a8178a29067bcc76e0f98e53c2edc1590b59a9b81ac39491d523af0528a2206"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.075} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 5, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 12.3, "profit_loss": -2630, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 12.3, "tickets": 30, "payout": 370} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ababf420844f6908`／Learning State `2266397b8afe`</sub>
