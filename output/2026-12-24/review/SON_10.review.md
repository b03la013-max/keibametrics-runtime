# 2026-12-24 SON_10 詳細反省（自動・実購入なし）

- 公式着順：10-9-3-6-4（上位3頭 [10, 9, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 2／3着 3；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "SON_10.r2", "ticket_sha256": "49d144fb5188e268d247b51405713b78ae4371e6391e0bf315c4df1c2f58bee0", "frozen_at": "2026-12-24T14:57:07.697829+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 4180／損益 1180／PFS 139.3%
- 参照：{"final_receipt_sha256": "d460f0055f7265a4d19b0c73cba098ff48fa553ac322f26a19479284bd4132d2", "result_receipt_sha256": "1b840a2b6f2aa0a0846d9962cd3902125ba333d610cff39d1e1346d0426a401b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "640eae811ac506cfbaa701f83d74691ba811c2226815858f97855fec2b2cf2b8", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 16310, "pfs": 123.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T06:00:17.205992+00:00", "source_receipt_sha256": "524f64374d1cec92017ec910b0ba4866649be8c66d2675501e19a77220ed5482", "signed_final_at": "2026-12-24T06:00:29.976529+00:00", "delivered_ticket_sha256": "7c91250f9f32cc31dd2f86838d5178d632e2fa931527b498ca46be3e455025a8", "settled_ticket_sha256": "d460f0055f7265a4d19b0c73cba098ff48fa553ac322f26a19479284bd4132d2", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 9, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 139.3, "profit_loss": 1180, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5755ac1025ddbe54`／Learning State `8738d343f4c6`</sub>
