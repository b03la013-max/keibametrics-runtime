# 2026-12-10 FNB_06 詳細反省（自動・実購入なし）

- 公式着順：10-6-7-9-5（上位3頭 [10, 6, 7]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 480／損益 -220／PFS 68.6%
- 参照：{"revision": "FNB_06.r2", "ticket_sha256": "ac64a72b478617062f182ecbe2e538efca18da3348f6aa1e0d2a561eddca3489", "frozen_at": "2026-12-10T16:35:04.136486+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 5150／損益 2150／PFS 171.7%
- 参照：{"final_receipt_sha256": "66606ed4ade385c8cfd3216caee562f521c9d9f7b7e94afb987b8330f040d5e8", "result_receipt_sha256": "bd3f34945fc85ba400ff64c93d2ecc181714599296b1ae546461dced44b9beb6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fa25a7b98f20342c6ea0bba75e246a900e605af99d705110429c52e1438bf6ec", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 5150, "pfs": 39.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T07:36:34.220909+00:00", "source_receipt_sha256": "c773cd5f41c1e00a9e30bacf89b98e154b1eccee8972145f9e0e14591be57f65", "signed_final_at": "2026-12-10T07:36:46.297611+00:00", "delivered_ticket_sha256": "17c77c723742d30650c80edcbb5be34e7914f954db1c38aa96dbf6e936c8d97a", "settled_ticket_sha256": "66606ed4ade385c8cfd3216caee562f521c9d9f7b7e94afb987b8330f040d5e8"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [10, 6, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 171.7, "profit_loss": 2150, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b8383859fa2aa5a3`／Learning State `252002a42014`</sub>
