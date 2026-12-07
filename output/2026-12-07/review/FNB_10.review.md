# 2026-12-07 FNB_10 詳細反省（自動・実購入なし）

- 公式着順：3-2-11-7-12（上位3頭 [3, 2, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 640／損益 -60／PFS 91.4%
- 参照：{"revision": "FNB_10.r2", "ticket_sha256": "ec1d1550ecbd79a0c804b40ce61a5b09001c3d484ddb4e5224b821cfce26c7b3", "frozen_at": "2026-12-07T18:56:02.815498+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 420／損益 -5580／PFS 7.0%
- 参照：{"final_receipt_sha256": "33742384b324438a6d89e6d7bf13ce6f21ddfaa3e6c09d98e7658553371baf0a", "result_receipt_sha256": "1b69855ddb229aefb46cc134b0540d82edc02e099cf2bf5132410721cee6a337", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "cd327c4a9023a21e1d55c5d6e981a855e9f377540c5018974a392c36a655ba80", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 1980, "pfs": 11.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T09:59:04.728114+00:00", "source_receipt_sha256": "6a9a7884af15106592f6e21b8a14586d69737ebced5eea3b55a093e7a626f59f", "signed_final_at": "2026-12-07T09:59:19.294542+00:00", "delivered_ticket_sha256": "74dff1d9623a7bc2b569c9da029bb25549a71051a6e96f52cfb578ab455d5205", "settled_ticket_sha256": "33742384b324438a6d89e6d7bf13ce6f21ddfaa3e6c09d98e7658553371baf0a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 7.0, "profit_loss": -5580, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 7.0, "tickets": 60, "payout": 420} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f15f056d375588d7`／Learning State `5da52f1e2cf8`</sub>
