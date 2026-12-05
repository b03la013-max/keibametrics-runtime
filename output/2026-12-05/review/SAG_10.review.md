# 2026-12-05 SAG_10 詳細反省（自動・実購入なし）

- 公式着順：2-6-8-7-1（上位3頭 [2, 6, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "SAG_10.r2", "ticket_sha256": "4bd21933692f0eb9ecd2c06ff5866a152f364defc5a9d31143389c262ae47402", "frozen_at": "2026-12-05T18:51:35.995501+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 None／返還 None／払戻 None／損益 None／PFS None%
- 参照：{"final_receipt_sha256": "0e47893d35d6a0929b52cb18910e7079a7818c61cf4f7d3c7fb628b1c9e3fe47", "result_receipt_sha256": null, "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "755c2662b7aa3007afd381bf8bc686bdf75220740555179c21c779fcb7606d23", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": null, "effective_revision": "REVISION_2", "source_at": "2026-12-05T10:27:14.636303+00:00", "source_receipt_sha256": "c55ed0819b4783f4d416ed4357949c5902cdc733a232aa4360ecd1f5e4419c44", "signed_final_at": "2026-12-05T10:27:28.260205+00:00", "delivered_ticket_sha256": "cb1f1d6296441f47485440dd02cfa20dff7c2c3ab57302ffc153c7151ea50aba", "settled_ticket_sha256": null}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | UNKNOWN | {"research_krs": ["SAG_10.r2"]} |
| TICKET | ISSUE | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | UNKNOWN | {"pfs": null, "profit_loss": null, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": null, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | "automatic review krs.post_result_evaluation = NOT_AVAILABLE (utility not frozen in FINAL)" | next formal races carry krs_prediction_utility in the FINAL package | check FINAL package krs_prediction_utility_shadow presence | KRS evaluation availability rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f1ef8110260ddf15`／Learning State ``</sub>
