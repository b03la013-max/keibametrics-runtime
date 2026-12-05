# 2026-12-05 KOC_01 詳細反省（自動・実購入なし）

- 公式着順：3-7-1-4-5（上位3頭 [3, 7, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered

## PAPER

- 1着の事前順位 2／2着 5／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_01.r2", "ticket_sha256": "8b59520da224e17c9266eb1c3ada7bad18a49d79e432d3133715df1a745bc17d", "frozen_at": "2026-12-05T14:05:01.545495+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 None／返還 None／払戻 None／損益 None／PFS None%
- 参照：{"final_receipt_sha256": "f477c79755c4fa95a4d8b82bdb4652276a3df145183b7b24e7f6a69110f3e5b8", "result_receipt_sha256": null, "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "547d3cee5f223e7f385c9704f1528d7d0569ff0ef2edd52e1d72dd1527ccb26d", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": null, "effective_revision": "REVISION_2", "source_at": "2026-12-05T05:42:17.070467+00:00", "source_receipt_sha256": "59f22c949d9dd17f4f0ff09c4902c6f38acca539cd0e2759d6c60304d639b4e6", "signed_final_at": "2026-12-05T05:42:27.117390+00:00", "delivered_ticket_sha256": "5ebc4d69db243a36933e397c7c2a12f5f55f9ecede2474eaa872d7a850503012", "settled_ticket_sha256": null}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（モルフェウス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | UNKNOWN | {"research_krs": ["KOC_01.r2"]} |
| TICKET | ISSUE | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | UNKNOWN | {"pfs": null, "profit_loss": null, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": null, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | "automatic review krs.post_result_evaluation = NOT_AVAILABLE (utility not frozen in FINAL)" | next formal races carry krs_prediction_utility in the FINAL package | check FINAL package krs_prediction_utility_shadow presence | KRS evaluation availability rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cc4dc97ed21fa44b`／Learning State ``</sub>
