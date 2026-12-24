# 2026-12-24 URW_04 詳細反省（自動・実購入なし）

- 公式着順：8-9-5-11-1（上位3頭 [8, 9, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 6／2着 2／3着 3；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "URW_04.r2", "ticket_sha256": "b29209542f491fbb67d88ea3fc2f137722f81fd99937b82b5145d7eac48e4236", "frozen_at": "2026-12-24T13:02:23.347981+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1180／損益 -1820／PFS 39.3%
- 参照：{"final_receipt_sha256": "f8b25949d1130a4d3118f5ea7ef173babc1ec0047b247118d924e2a8d9209be6", "result_receipt_sha256": "31f0cfcda0a7d8a9e9473d31996f6cb4149068d649b6d1ce040e0395a3b9ad6a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1f3a2d015b6d7290dcfe6bc737b28ccba21132d6a03d8b7dd5253f3bb6685dd8", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 37250, "pfs": 238.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T04:11:04.193587+00:00", "source_receipt_sha256": "1e1edf4ea702b5b6947a0489da9ff10186c8c3377a8aa359503377c7d3163b0c", "signed_final_at": "2026-12-24T04:11:17.824335+00:00", "delivered_ticket_sha256": "747a669521d1d69976c3d30de56edb714a9168c9ec8c66674fcbd3ddc3b072a2", "settled_ticket_sha256": "f8b25949d1130a4d3118f5ea7ef173babc1ec0047b247118d924e2a8d9209be6", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 7, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 9, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 39.3, "profit_loss": -1820, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 39.3, "tickets": 30, "payout": 1180} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `624122ba72a76a26`／Learning State `f8ba3a3ed8cc`</sub>
