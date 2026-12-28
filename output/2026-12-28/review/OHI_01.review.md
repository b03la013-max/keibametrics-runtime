# 2026-12-28 OHI_01 詳細反省（自動・実購入なし）

- 公式着順：6-13-5-4-7（上位3頭 [6, 13, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 980／損益 280／PFS 140.0%
- 参照：{"revision": "OHI_01.r2", "ticket_sha256": "d9cabac5ccf7702d53e7c5f296ddd9dc60ceb4f0c0d9d810d9cae350a6cf2d33", "frozen_at": "2026-12-28T14:44:05.395351+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 8310／損益 2310／PFS 138.5%
- 参照：{"final_receipt_sha256": "44547bddd7b841af2bcb85fdbe3877eb730e183d3eae1e39f4eac00af5e38cd1", "result_receipt_sha256": "7a3db42533e28afbd746497f863dbc5c0be23596d4d7ea74466bae05710f2f90", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "63be2dc8f3a731e31885a42630bd2526b563fe97e34be9ea9d3ebba1deab9773", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 7510, "pfs": 41.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-28T05:46:29.125092+00:00", "source_receipt_sha256": "ea36ef2ecb12dbf5a502fe391b68a7101ec4f105a03cbce94cff2033684a6a34", "signed_final_at": "2026-12-28T05:46:45.047370+00:00", "delivered_ticket_sha256": "434f655daad4270168fb0e2f9d1ee92fa508c7c5380523e0e415d8e1af13bd75", "settled_ticket_sha256": "44547bddd7b841af2bcb85fdbe3877eb730e183d3eae1e39f4eac00af5e38cd1", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 9, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 13, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 138.5, "profit_loss": 2310, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a0f5d7e95ca96231`／Learning State `644a23a234b2`</sub>
