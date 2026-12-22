# 2026-12-22 KNZ_08 詳細反省（自動・実購入なし）

- 公式着順：10-7-8-5-3（上位3頭 [10, 7, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 350／損益 -350／PFS 50.0%
- 参照：{"revision": "KNZ_08.r2", "ticket_sha256": "7e9923980df386dd1b5a64e0b284816e67fc80bc4351095a59af7120e8c7da51", "frozen_at": "2026-12-22T15:47:22.349141+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 21640／損益 15640／PFS 360.7%
- 参照：{"final_receipt_sha256": "3c9d81c1a2ce33fc64f0fe1828d3df328c6bcbe85cb57e14cdd096040742dc93", "result_receipt_sha256": "07f2460d15256b57facc2152529cea09d89dd187b5585736f256d41ce3651648", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "96a3264e509dafc95f61014fe6c107cb6aec474f06baa2e4e6242177a77ebf51", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 19560, "pfs": 148.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T06:53:27.462810+00:00", "source_receipt_sha256": "8138439a4893ab59535ee179e0e4c9c5696a344634a23343c84a0d0815dd6010", "signed_final_at": "2026-12-22T06:53:37.432223+00:00", "delivered_ticket_sha256": "00e219ccea732251a4d06a5b2a8365bfe0c162aa1c5dd12538d5efb257ea8e1b", "settled_ticket_sha256": "3c9d81c1a2ce33fc64f0fe1828d3df328c6bcbe85cb57e14cdd096040742dc93"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 4, "SRI-L": 2, "T3I-L": 6, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 360.7, "profit_loss": 15640, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `659a94f0b74c774c`／Learning State `8698ff870320`</sub>
