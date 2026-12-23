# 2026-12-23 SON_07 詳細反省（自動・実購入なし）

- 公式着順：6-5-2-10-4（上位3頭 [6, 5, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 5／3着 7；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_07.r2", "ticket_sha256": "36c7032b3033ae75fc5f1180213e2562a0490ca0ea9ad11f2c2241d7f3715b37", "frozen_at": "2026-12-23T13:23:12.254911+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 3440／損益 440／PFS 114.7%
- 参照：{"final_receipt_sha256": "88991064edf6af9e40943b7b51aa3bbc437162ca45b68b847ee1f8283fd336d8", "result_receipt_sha256": "f4a5606861846f58769294a611631d41a668c8bbbcb1bafe1044b08ce4f8af20", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "10d18ac397d992600cd140fb4097a34eaf7277e521c9a09a63c81b05cc6637d6", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 29820, "pfs": 225.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T04:44:36.146046+00:00", "source_receipt_sha256": "8918375a8c3e92d7fe9cec77b6146353ecc7bbb61181cf30f1d1418af143ef98", "signed_final_at": "2026-12-23T04:44:44.557558+00:00", "delivered_ticket_sha256": "15d6c3150bbc7655a934c6680f7500bb1c9b6273b6b4df6281c09474221cdcd9", "settled_ticket_sha256": "88991064edf6af9e40943b7b51aa3bbc437162ca45b68b847ee1f8283fd336d8"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.034} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 114.7, "profit_loss": 440, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5996d8d63b988177`／Learning State `526de7787ab1`</sub>
