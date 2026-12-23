# 2026-12-23 SON_11 詳細反省（自動・実購入なし）

- 公式着順：7-6-10-11-3（上位3頭 [7, 6, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "SON_11.r2", "ticket_sha256": "9256601651df1bb6c24c90d36c3f02a7b1465184af09405fa0bbd6801947edd0", "frozen_at": "2026-12-23T15:27:18.967493+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1760／損益 -1240／PFS 58.7%
- 参照：{"final_receipt_sha256": "45f008e2e1e86fb6eac23621877b8086250b1d17e1dd9be763d09abd2b818f31", "result_receipt_sha256": "df10d254e1c480551071f4b518c1b047345165a6a5e030d151f0611d81357376", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c930e243df3f71270774bee97afeef173e1310727ce2ef125c9da9f22eef8de2", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 20140, "pfs": 139.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T06:29:22.444807+00:00", "source_receipt_sha256": "137d4eefbec5b2e1c53ed953676a9b65d3330164e24ba0d83e65c794a41b505a", "signed_final_at": "2026-12-23T06:29:30.871948+00:00", "delivered_ticket_sha256": "abf3ba371c45436d54be13a8fdfdb7ad795c62b7f73c79b2c6c8b44f79648afb", "settled_ticket_sha256": "45f008e2e1e86fb6eac23621877b8086250b1d17e1dd9be763d09abd2b818f31"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.034} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 6, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 58.7, "profit_loss": -1240, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 58.7, "tickets": 30, "payout": 1760} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `da38a61f0e713272`／Learning State `7b39e99a3a5d`</sub>
