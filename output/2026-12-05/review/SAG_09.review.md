# 2026-12-05 SAG_09 詳細反省（自動・実購入なし）

- 公式着順：9-3-6-1-5（上位3頭 [9, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered

## PAPER

- 1着の事前順位 1／2着 7／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 130／損益 -670／PFS 16.2%
- 参照：{"revision": "SAG_09.r2", "ticket_sha256": "b64f6bfa234e35deaa8c7ee230a60d3ccf3969c126b867cd2622f29fe42358cf", "frozen_at": "2026-12-05T18:20:10.723528+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 None／返還 None／払戻 None／損益 None／PFS None%
- 参照：{"final_receipt_sha256": "ceeb62cdf75eb9cae2f7827343cb1dff0cd598c07c0b0eb7619257a53bb9ea7c", "result_receipt_sha256": null, "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0df9f40c994d2366032335451d6859277b8633f49d4a1a0ef2dcd6bf43899c3a", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": null, "effective_revision": "REVISION_2", "source_at": "2026-12-05T09:55:06.242819+00:00", "source_receipt_sha256": "6c809d3b1b4108579d9950592aad03ccccfbf1002bf867ebc7b56c306071e562", "signed_final_at": "2026-12-05T09:55:18.135863+00:00", "delivered_ticket_sha256": "e2623d689f101e1d28f7e79f8c2e70257ea2e86d06c57adcc5765cf131195172", "settled_ticket_sha256": null}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | UNKNOWN | {"research_krs": ["SAG_09.r2"]} |
| TICKET | ISSUE | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | UNKNOWN | {"pfs": null, "profit_loss": null, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": null, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | "automatic review krs.post_result_evaluation = NOT_AVAILABLE (utility not frozen in FINAL)" | next formal races carry krs_prediction_utility in the FINAL package | check FINAL package krs_prediction_utility_shadow presence | KRS evaluation availability rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cd70377a1f48a2aa`／Learning State ``</sub>
