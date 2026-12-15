# 2026-12-15 KSM_04 詳細反省（自動・実購入なし）

- 公式着順：8-7-3-4-2（上位3頭 [8, 7, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 110／損益 -590／PFS 15.7%
- 参照：{"revision": "KSM_04.r2", "ticket_sha256": "17120fb65a5c0a8dc2df88cb98f6df75b8640951f6270c3fef33760e33192ffb", "frozen_at": "2026-12-15T11:57:20.755151+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1400／損益 -1600／PFS 46.7%
- 参照：{"final_receipt_sha256": "ab943df0dd503e7f51e3d758da255b9860789e841929377af3deec5b11b1a6a5", "result_receipt_sha256": "98d8cda4eb6ac34f34fb5831be6b9289521eddd2bfdf7bebb2cf9ed4dafe096d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c7d586cffc619202af519c4b0788b7605f8b1f663f1e845327971aa3aa0848a0", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 1400, "pfs": 13.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T02:59:30.073248+00:00", "source_receipt_sha256": "009a834b2636e70bbc40af466ef5b5d227ac9735eef6de869d9de66e0ac57065", "signed_final_at": "2026-12-15T02:59:41.525811+00:00", "delivered_ticket_sha256": "a5f1dc7bf146b9add6567985e3b05a8be07fec9122fff8fcb3d0e73ff06289af", "settled_ticket_sha256": "ab943df0dd503e7f51e3d758da255b9860789e841929377af3deec5b11b1a6a5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（カヴァティーナ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 7, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 46.7, "profit_loss": -1600, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 46.7, "tickets": 30, "payout": 1400} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d9390f6620768c9d`／Learning State `78f987031518`</sub>
