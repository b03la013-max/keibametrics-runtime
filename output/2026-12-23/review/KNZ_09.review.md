# 2026-12-23 KNZ_09 詳細反省（自動・実購入なし）

- 公式着順：3-6-1-7-4（上位3頭 [3, 6, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 480／損益 -220／PFS 68.6%
- 参照：{"revision": "KNZ_09.r2", "ticket_sha256": "0a66663db4ba487ebfc2192a318696e6d538b027d3af725092b678173c9f06a0", "frozen_at": "2026-12-23T16:19:47.552062+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1340／損益 -1660／PFS 44.7%
- 参照：{"final_receipt_sha256": "6232c4aa17d00f6b68f80befb30c0e3217f48b496d1e6d2023e5a5d7b5dd26cf", "result_receipt_sha256": "3278021165b7f49d09bad3804f90e98e90fbdf772419f33512362ebc93fa8c55", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "99ab65ef97b97e1e9211e93ccb8f1a2d0bf9b6dfba7ea39689a00d035a95742a", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 980, "pfs": 7.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T07:28:07.709794+00:00", "source_receipt_sha256": "08635bce31a7c3e161668ffbdc92e62daa062413f6b787a855153f6665cc71e6", "signed_final_at": "2026-12-23T07:28:15.575129+00:00", "delivered_ticket_sha256": "58e25974f06469c78cc61d1f26f101729f2b0f092ff8520d469b0cc9b52a065d", "settled_ticket_sha256": "6232c4aa17d00f6b68f80befb30c0e3217f48b496d1e6d2023e5a5d7b5dd26cf"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 6}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スペシャルサンデー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 6, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 44.7, "profit_loss": -1660, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 44.7, "tickets": 30, "payout": 1340} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `805d3fc7989fc090`／Learning State `ffb40e3e504c`</sub>
