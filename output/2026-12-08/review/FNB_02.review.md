# 2026-12-08 FNB_02 詳細反省（自動・実購入なし）

- 公式着順：4-10-11-7-1（上位3頭 [4, 10, 11]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 10；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 340／損益 -1260／PFS 21.2%
- 参照：{"revision": "FNB_02.r2", "ticket_sha256": "10952af43bde33aa6a7c3d506dd523186ce010f08bef1eca64387e10a0241406", "frozen_at": "2026-12-08T14:28:24.013543+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 340／損益 -5660／PFS 5.7%
- 参照：{"final_receipt_sha256": "c440610f9b0c0325ed5f9d9231a938a7496ada40b2c26292425d8d7568ba25f4", "result_receipt_sha256": "8bea479e66e4422f1640767977ce1b6c9d0a31a3b81af43f7dc2a20bf0da452d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0e08b4e164819753d4c45004c5bec37710ce87da346dd196fa6905494730e65a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 11710, "pfs": 81.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T05:30:31.470815+00:00", "source_receipt_sha256": "1627e90150e00b5ac13f7d7b9341028c2e26939fbde63a6a061a3000fdf2abd1", "signed_final_at": "2026-12-08T05:30:44.598564+00:00", "delivered_ticket_sha256": "086b5a0cdab6ec51b4dfb3345ffc64f7027b1f6a84e73b867173609587fe58bf", "settled_ticket_sha256": "c440610f9b0c0325ed5f9d9231a938a7496ada40b2c26292425d8d7568ba25f4"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 2, "SRI-L": 7, "T3I-L": 7, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 10, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 5.7, "profit_loss": -5660, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 5.7, "tickets": 60, "payout": 340} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9de6fea8455d5dd1`／Learning State `598371e5c109`</sub>
