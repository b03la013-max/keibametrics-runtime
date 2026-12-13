# 2026-12-13 SAG_08 詳細反省（自動・実購入なし）

- 公式着順：6-1-5-4-2（上位3頭 [6, 1, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 330／損益 -1270／PFS 20.6%
- 参照：{"revision": "SAG_08.r2", "ticket_sha256": "c07441aa655146e8816a953a33983a2b2e198da5584fe6d3b776f961c9eff46a", "frozen_at": "2026-12-13T18:32:28.051093+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 7080／損益 4080／PFS 236.0%
- 参照：{"final_receipt_sha256": "b125a54a64969126a6ca34376002295f4663cbf3fd7d60427f1a9f20824bd85c", "result_receipt_sha256": "5ab064761aa655ff5f75fba0576f595b9d04cbae3910116cf06df8c1a7417aae", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7b68b7e515bb2e57b5a3a35032b63066ec9f5e1c2facab6961d8b2271a5f1cbd", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 7080, "pfs": 78.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T09:41:46.872768+00:00", "source_receipt_sha256": "8e92a7e245076cf0e925bffebc3287cf62c3f5b2cd1b8834b4d95ee214d881e9", "signed_final_at": "2026-12-13T09:41:57.659608+00:00", "delivered_ticket_sha256": "e1429b0d7a7463636fa4f1b790153be3519bb24bb4c3d0857f585993148aed11", "settled_ticket_sha256": "b125a54a64969126a6ca34376002295f4663cbf3fd7d60427f1a9f20824bd85c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.074} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（フクノスナノバラ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 1, 5], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 236.0, "profit_loss": 4080, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b1ed339c2955df90`／Learning State `0beffafb0523`</sub>
