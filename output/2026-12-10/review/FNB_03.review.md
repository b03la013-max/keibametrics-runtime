# 2026-12-10 FNB_03 詳細反省（自動・実購入なし）

- 公式着順：4-10-5-11-7（上位3頭 [4, 10, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1090／損益 -510／PFS 68.1%
- 参照：{"revision": "FNB_03.r2", "ticket_sha256": "dbf67ea369440f08fb98e77f61d6c84ea653390f6147c083d66ffe7769a8953a", "frozen_at": "2026-12-10T15:00:08.766776+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 870／損益 -2130／PFS 29.0%
- 参照：{"final_receipt_sha256": "5d379670d5e1d6a73dfc66fc2eebbdbcc6adb17a90e1ff36a0e6d362fd771707", "result_receipt_sha256": "ab61729143ff006cd791bc5dbd691f947a051f1ebb5fad11cc31fdf6fa834d6b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d1f9aae3763a27213245aed185926f2eb58ac3dea7e11eedca43a02fae524ad7", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 870, "pfs": 5.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T06:02:39.733020+00:00", "source_receipt_sha256": "1ac8dd11f39b0d4b2b54e308d5a12ad001a3fe107d8ccd32d3fbc28dd51dbf3e", "signed_final_at": "2026-12-10T06:02:52.857795+00:00", "delivered_ticket_sha256": "59b29a51a32438cf1ca72b7fcef5e6cffa2057e76642f187419087da07d8f607", "settled_ticket_sha256": "5d379670d5e1d6a73dfc66fc2eebbdbcc6adb17a90e1ff36a0e6d362fd771707"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 7, "SRI-L": 6, "T3I-L": 3, "HPI-L": 7}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 10, 5], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 29.0, "profit_loss": -2130, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 29.0, "tickets": 30, "payout": 870} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e9a4879e1f92deab`／Learning State `3e7e07fbaaab`</sub>
