# 2026-12-30 MIZ_12 詳細反省（自動・実購入なし）

- 公式着順：10-7-6-11-9（上位3頭 [10, 7, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 8／2着 2／3着 4；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "MIZ_12.r2", "ticket_sha256": "069351f5c9d16204f7be80bc3b5f2ad18ab062109a779a7e85df8b63443331fc", "frozen_at": "2026-12-30T16:17:21.718115+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6940／損益 940／PFS 115.7%
- 参照：{"final_receipt_sha256": "cea4cbff3f72fe467d752c1d34a329ab452ea8d7b4398efb925d2d44c7b1f90d", "result_receipt_sha256": "191b095dfc01c638dd94042e697d9e92a60474d4c20477f4338238a0e876e84c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "671a9bdc1fac0f02b259a2f5f62796bc00cbe32614b9d4c5dfd1c5594887ba00", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 6090, "pfs": 39.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T07:25:05.947159+00:00", "source_receipt_sha256": "34d1a3a455842b3c59d3eee22d93a717979f65bcc4946ceb7178da823e99b9da", "signed_final_at": "2026-12-30T07:25:15.423115+00:00", "delivered_ticket_sha256": "5cfaa50daf418c1dfe9c914659cf445245e0eaa24a369240124f3d8718805900", "settled_ticket_sha256": "cea4cbff3f72fe467d752c1d34a329ab452ea8d7b4398efb925d2d44c7b1f90d", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（イタズラベガ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 7, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 115.7, "profit_loss": 940, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ac9b342431983a04`／Learning State `5cecfbf07f9f`</sub>
