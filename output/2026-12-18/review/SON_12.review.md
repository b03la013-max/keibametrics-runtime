# 2026-12-18 SON_12 詳細反省（自動・実購入なし）

- 公式着順：6-9-12-1-5（上位3頭 [6, 9, 12]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 8／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_12.r2", "ticket_sha256": "582f21baa2ab2dded778c44d80ac6ef1fc8d1ac68fffddbcfab00d13530e7d3e", "frozen_at": "2026-12-18T15:52:39.538147+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 13980／損益 7980／PFS 233.0%
- 参照：{"final_receipt_sha256": "e6f4f1b85e1dbd38a15192282543ce4236aee59e64ca38121f49d716b8f374ec", "result_receipt_sha256": "8377827c7c410a17ea4aaf252acb3a5807f29962deb1541799f72ea36184416f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5b85f333c52fa647efee3b806bdb79bc9036736826eb5826a39485b1df536782", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 13980, "pfs": 89.6}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T07:27:08.149065+00:00", "source_receipt_sha256": "defa78556217694d7c87d938a4c9d9a224182b0acbe39f219280b3d0216f3eac", "signed_final_at": "2026-12-18T07:27:21.663296+00:00", "delivered_ticket_sha256": "a571937a268411ec1f786b312427105b01db5c230408a447497945ef2adc9f03", "settled_ticket_sha256": "e6f4f1b85e1dbd38a15192282543ce4236aee59e64ca38121f49d716b8f374ec"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 3, "SRI-L": 4, "T3I-L": 6, "HPI-L": 5}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 9, 12], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 233.0, "profit_loss": 7980, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `45f51b3a862d5c9b`／Learning State `ab9fd260aff4`</sub>
