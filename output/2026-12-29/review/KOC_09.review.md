# 2026-12-29 KOC_09 詳細反省（自動・実購入なし）

- 公式着順：9-5-6-3-7（上位3頭 [9, 5, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 11；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 180／損益 -520／PFS 25.7%
- 参照：{"revision": "KOC_09.r2", "ticket_sha256": "add94ff6018540a4cc2dc3f6185d737e746e03803a0b8baea965ba153b0eb02c", "frozen_at": "2026-12-29T18:31:16.668219+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6550／損益 550／PFS 109.2%
- 参照：{"final_receipt_sha256": "d18219fc179d3e7c2eee9e12deffcd6c6e6fd0322c3a09e1ba11c3f38938303e", "result_receipt_sha256": "b55a36f127905f21d05ff81ba01a9940a0dc6c4d103a894dd7b7ed536c559b33", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ba32f8eb7f49cd1178516596afe925790e8e63e690fa137fa108280fb03f7b46", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 6550, "pfs": 42.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T09:45:00.513589+00:00", "source_receipt_sha256": "bb966b74d59f2a0e755ad5e132ec340f6b843e189163b7bd7de0e59b1cb10b19", "signed_final_at": "2026-12-29T09:45:09.709241+00:00", "delivered_ticket_sha256": "794f341f610ac778aa06d08a95c197e923b4252fc0f980fd2878d2c779e51be7", "settled_ticket_sha256": "d18219fc179d3e7c2eee9e12deffcd6c6e6fd0322c3a09e1ba11c3f38938303e", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.106} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 5, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 109.2, "profit_loss": 550, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8862ee594e247c40`／Learning State `707a0b947a7c`</sub>
