# 2026-12-10 FNB_07 詳細反省（自動・実購入なし）

- 公式着順：14-9-3-11-8（上位3頭 [14, 9, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 4／2着 10／3着 5；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_07.r2", "ticket_sha256": "661c69bc2f6484f2508185332ccfaa2e76d2641e9c166be4c5075d81ee6fc5a9", "frozen_at": "2026-12-10T17:05:14.550596+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 11／3着 1；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "738f0c007c5e490f2c707a4362b7ab347bb7a212eee1b6e8c4e64cc23f2205d9", "result_receipt_sha256": "acf20cccd93a03fa344256201adb8668c75ec0dd2877f1fa4b0b90b81b4d04d2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "79fc3580c3432515eaa1dc2d2a044471fca923ff8794540947b93ccd025d4d7d", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 1200, "effective_invest": 16800, "payout": 14430, "pfs": 85.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T08:06:44.291213+00:00", "source_receipt_sha256": "df5697682d85f922da3c72d92b404104edf47952541ef650da124d0ecb4b9328", "signed_final_at": "2026-12-10T08:06:58.663775+00:00", "delivered_ticket_sha256": "06cd78d3da795ad2bb68ea2ae0e14a97fbebc4ba9661e61588532fdae1956e0e", "settled_ticket_sha256": "738f0c007c5e490f2c707a4362b7ab347bb7a212eee1b6e8c4e64cc23f2205d9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [5]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 8, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 3, "second_pre_rank": 11, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [14, 9, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 11} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9859e499776a6212`／Learning State `3f4147a454e3`</sub>
