# 2026-12-07 SAG_11 詳細反省（自動・実購入なし）

- 公式着順：11-5-9-1-4（上位3頭 [11, 5, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1150／損益 -450／PFS 71.9%
- 参照：{"revision": "SAG_11.r2", "ticket_sha256": "944eeb379c00ac60c44998b958b68bec7ab8d387dd1243b6e245d3060fa2d5d5", "frozen_at": "2026-12-07T19:20:16.010885+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2520／損益 -3480／PFS 42.0%
- 参照：{"final_receipt_sha256": "59724498fa962867413a3501aac3f65036eb633d3fba4fa5c29fe59a6b00d016", "result_receipt_sha256": "61b43aa7c06031197773226dc65180fa2b8174a3d998308608b601ab03146de5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6c3325572af30daa140694fac1eb6d37854bf92c402d4c8013c566b4fa2656f6", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2520, "pfs": 17.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T10:23:18.966004+00:00", "source_receipt_sha256": "9732dd91754067dd40bc1fdad28bfe370fd018b5e318319a2c4a9e62e67116af", "signed_final_at": "2026-12-07T10:23:32.249006+00:00", "delivered_ticket_sha256": "6fe962ffb6e718fc3348be23062086da9489914aecc1f68942b18ef193434d5b", "settled_ticket_sha256": "59724498fa962867413a3501aac3f65036eb633d3fba4fa5c29fe59a6b00d016"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（センゴクブショウ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [11, 5, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 42.0, "profit_loss": -3480, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 42.0, "tickets": 60, "payout": 2520} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f3202958917384bb`／Learning State `92a73685a0f9`</sub>
