# 2026-12-30 MIZ_03 詳細反省（自動・実購入なし）

- 公式着順：9-11-8-10-7（上位3頭 [9, 11, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 False；Pair条件付き3着 True
- 投資 800／返還 0／払戻 3650／損益 2850／PFS 456.2%
- 参照：{"revision": "MIZ_03.r2", "ticket_sha256": "8bd1eee6a674a277b9d3534a6ca0a51bf2277c6ab86c81420634078327dd1ba2", "frozen_at": "2026-12-30T11:02:10.663211+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 15140／損益 9140／PFS 252.3%
- 参照：{"final_receipt_sha256": "6509ffec64f7915840c3055c4d352db182acb32a70d9b07166d34b4b8a9a9e3c", "result_receipt_sha256": "d76249b14ffa0db46caced1a781f8e000da44c988855141384183e3c135c5907", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b0bac3d05107fda02d91a42f3f018b2a2e839f445df3899c0a204af2da24b7be", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 11620, "pfs": 74.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T02:04:43.267406+00:00", "source_receipt_sha256": "7dc826f214bce3f15111e9922b6ecbe441f8c9d00a290d3917bb9d7539601db2", "signed_final_at": "2026-12-30T02:04:53.168872+00:00", "delivered_ticket_sha256": "b197c5aa7010a7949ec29da40484df95f1964ea0de41d0a1e49c7defc8126e02", "settled_ticket_sha256": "6509ffec64f7915840c3055c4d352db182acb32a70d9b07166d34b4b8a9a9e3c", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 11, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 252.3, "profit_loss": 9140, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e4bfffb5ba34ac11`／Learning State `060367e98673`</sub>
