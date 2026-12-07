# 2026-12-07 MIZ_04 詳細反省（自動・実購入なし）

- 公式着順：5-8-10-7-3（上位3頭 [5, 8, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 310／損益 -390／PFS 44.3%
- 参照：{"revision": "MIZ_04.r2", "ticket_sha256": "4b8c522f769122e23e0c942915585184000d90857b11c4283d592c08bb503eb5", "frozen_at": "2026-12-07T11:35:16.415752+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 730／損益 -5270／PFS 12.2%
- 参照：{"final_receipt_sha256": "fe87406630de3bd1a2d7043a4ad011d33f8a8a7ad8a48de45dbab9133a8148f2", "result_receipt_sha256": "0756274e0919bbe8c2c5e06bb4b604ccdbb6d9071f4fe01095f72f193c1fdccd", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "797cca7fb78b1e80c3fe9fd3cdf84b89b18a6ec5671ae5d379e2d20914fd20cd", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 730, "pfs": 5.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T02:39:47.614659+00:00", "source_receipt_sha256": "ebe8f972783571accea361e61797be397e231b637f00d61f8b08b6d241306a79", "signed_final_at": "2026-12-07T02:40:00.322880+00:00", "delivered_ticket_sha256": "4bb8c613d442acefb05c2c3b1031435b706d9edb31b0a4a551c65babd5c3f1ea", "settled_ticket_sha256": "fe87406630de3bd1a2d7043a4ad011d33f8a8a7ad8a48de45dbab9133a8148f2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 8, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 12.2, "profit_loss": -5270, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 12.2, "tickets": 60, "payout": 730} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `96d0a4936f5ae390`／Learning State `d6433e5217cf`</sub>
