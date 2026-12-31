# 2026-12-31 MIZ_02 詳細反省（自動・実購入なし）

- 公式着順：7-5-9-10-11（上位3頭 [7, 5, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1590／損益 890／PFS 227.1%
- 参照：{"revision": "MIZ_02.r2", "ticket_sha256": "66861a1ed1aa73f4666c61c36a7fd239e49577593fc959795ea8f0e65b30b667", "frozen_at": "2026-12-31T10:23:21.739376+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 12590／損益 6590／PFS 209.8%
- 参照：{"final_receipt_sha256": "ff9052a1162d5a03a22f198bf6678d88f8c59bedfd5881983f4afd6c6e781254", "result_receipt_sha256": "687e12972d3ad129accabe4657bb960da671e78e87d6c4d50ad2f2875294ac66", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e14d4bc9c7445da5c60eee2e29f4c9f3c6afcbdf526aea61dd71559a24ff77dc", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 11000, "pfs": 76.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T01:25:25.382914+00:00", "source_receipt_sha256": "118db374ef1cc73eb59063014f0c22cf9dd761986345043452c94fc83272969b", "signed_final_at": "2026-12-31T01:25:34.270717+00:00", "delivered_ticket_sha256": "7d4693da4eb307c44ae7154f01d55d038bf8520180a4430d9fa6e5d20210514e", "settled_ticket_sha256": "ff9052a1162d5a03a22f198bf6678d88f8c59bedfd5881983f4afd6c6e781254", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 5, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 209.8, "profit_loss": 6590, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4e5cd41ffd7bac1e`／Learning State `cfdd4a8b8a57`</sub>
