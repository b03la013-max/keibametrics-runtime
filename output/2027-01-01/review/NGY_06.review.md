# 2027-01-01 NGY_06 詳細反省（自動・実購入なし）

- 公式着順：10-5-11-4-2（上位3頭 [10, 5, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 11；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 210／損益 -490／PFS 30.0%
- 参照：{"revision": "NGY_06.r2", "ticket_sha256": "990b3ef298d55026b82c2d9cbd1001af4015da3bf02c4f1452137e682a71c4d0", "frozen_at": "2027-01-01T14:32:19.421751+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6430／損益 430／PFS 107.2%
- 参照：{"final_receipt_sha256": "d973e3857dda509afd67109055f0616b806b6e6ec9c51d9807a21ec6018bd3af", "result_receipt_sha256": "d3756bba1210f8f8847c9d70043c009dc485d308b9b9b3b29231d645c83cf168", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0dae7ac83d72c9a9f970e776213a933bda56e3077249c7a41a18fbe8c7297be3", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 6430, "pfs": 44.7}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T05:34:41.419335+00:00", "source_receipt_sha256": "f434b23b8182af4e8af527115311db5f8d4dfad3bc568592946dc8a7028e1f82", "signed_final_at": "2027-01-01T05:34:50.415832+00:00", "delivered_ticket_sha256": "bd2690644904b9a5aecc40629b46afd5ada43b75ac8e8d2aabf8e3ddf714e9bb", "settled_ticket_sha256": "d973e3857dda509afd67109055f0616b806b6e6ec9c51d9807a21ec6018bd3af", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [7]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 8}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（チョコレートケーキ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 5, 11], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CO |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 107.2, "profit_loss": 430, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `785c87e0dd332a78`／Learning State `f36ba916b732`</sub>
