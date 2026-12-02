# 2026-12-02 KSM_06 詳細反省（自動・実購入なし）

- 公式着順：2-12-6-5-1（上位3頭 [2, 12, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 470／損益 -230／PFS 67.1%
- 参照：{"revision": "KSM_06.r2", "ticket_sha256": "b75413acac2b085a6c9ded659dbefbc0e36d4864900d4c46315ba07f58e1112f", "frozen_at": "2026-12-02T12:15:08.050538+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1730／損益 -4270／PFS 28.8%
- 参照：{"final_receipt_sha256": "e80a4a2a449a92b43dc555f20ce99e067a352d816c5e75ff48eb595a0fffde74", "result_receipt_sha256": "84f4d6007bba293d8064403342ab8c495096cf77934c3b95933a28ad4d1cda67", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ab7430305a918d0f73dbeefca4ed29d94846ba6a0e3538bb3ef2735627bda704", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 5740, "pfs": 36.8}, "effective_revision": "REVISION_2", "source_at": "2026-12-02T03:50:16.909219+00:00", "source_receipt_sha256": "cd6ee0d0fe2eb399ef25f3253cab10c90aa675a34ccfe43b1bb88c3bf89a7463", "signed_final_at": "2026-12-02T03:50:29.863012+00:00", "delivered_ticket_sha256": "a18ca8ec7c5f6780ed79631b55f70fc10b8eb48ebe633c935aa77dbadaede323", "settled_ticket_sha256": "e80a4a2a449a92b43dc555f20ce99e067a352d816c5e75ff48eb595a0fffde74"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 5, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（カヴァティーナ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 12, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 28.8, "profit_loss": -4270, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 28.8, "tickets": 60, "payout": 1730} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `60e13b15d5220975`／Learning State `3420391d5bbd`</sub>
