# 2026-12-05 KOC_12 詳細反省（自動・実購入なし）

- 公式着順：8-6-11-2-7（上位3頭 [8, 6, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 6／2着 8／3着 11；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_12.r2", "ticket_sha256": "43b0ac59e545603d3c127ac523b97da8c76fe4b819ce55dd7811da117d9b6d3d", "frozen_at": "2026-12-05T20:05:20.463160+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 7／2着 4／3着 11；W False・P2 True・P3 True
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 None／返還 None／払戻 None／損益 None／PFS None%
- 参照：{"final_receipt_sha256": "d3c4c4162bd04ecd153d7ff1edf53b439e39184551d9135e4625584ee8a89d37", "result_receipt_sha256": null, "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e11fd4dbb0de1f588fbd95c1f6bf60a0f521b15f7b7eb42e9617655bf5f3dfeb", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": null, "effective_revision": "REVISION_2", "source_at": "2026-12-05T11:41:05.219339+00:00", "source_receipt_sha256": "e7b7ea89d2b5bee532710bbd7c99f561027ccc8ffa2b6eb0a4db504e0462793f", "signed_final_at": "2026-12-05T11:41:18.538035+00:00", "delivered_ticket_sha256": "185a01387089ff07aa4a662c417a0d08a1d76e5ae15e263d1df77ab59cc2e461", "settled_ticket_sha256": null}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 2, "HPI-L": 7}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（コスモシーウルフ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 7, "second_pre_rank": 4, "third_pre_rank": 11, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | UNKNOWN | {"research_krs": ["KOC_12.r2"]} |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | UNKNOWN | {"pfs": null, "profit_loss": null, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": null, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | "automatic review krs.post_result_evaluation = NOT_AVAILABLE (utility not frozen in FINAL)" | next formal races carry krs_prediction_utility in the FINAL package | check FINAL package krs_prediction_utility_shadow presence | KRS evaluation availability rate |
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 7, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `34384adba2c9b995`／Learning State ``</sub>
