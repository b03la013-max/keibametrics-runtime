# 2026-12-30 MIZ_07 詳細反省（自動・実購入なし）

- 公式着順：5-6-8-10-7（上位3頭 [5, 6, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 100／払戻 1150／損益 350／PFS 143.8%
- 参照：{"revision": "MIZ_07.r2", "ticket_sha256": "c06ea928cc2502039e0b76722225e12ab30ca56d8335c6b8b4f56654ec704c63", "frozen_at": "2026-12-30T13:22:18.211559+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 4300／返還 1700／払戻 4610／損益 310／PFS 107.2%
- 参照：{"final_receipt_sha256": "93465d9c285f2c6d824f263b070085eacdd9b2e496ec6725b3a3bb027721adb3", "result_receipt_sha256": "4ea01052ae8cbcd66bee1b5e9427523222b0af8513e8ead504b28078746f1086", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "036722ffa108d3a8f91084a624edf8c811fd9a2b58936202f57d5fa298b7fc7e", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 3900, "effective_invest": 9300, "payout": 4610, "pfs": 49.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T04:29:05.066080+00:00", "source_receipt_sha256": "7bd3a9defb20ccfbf4a10d66276813fc74b439b9eb21bff4c6fc3d4e1eee18d9", "signed_final_at": "2026-12-30T04:29:12.734662+00:00", "delivered_ticket_sha256": "9de0978bfbf00eb2111f055471e399d3a92819ae6190fd883aaf5ee6bb77a2fd", "settled_ticket_sha256": "93465d9c285f2c6d824f263b070085eacdd9b2e496ec6725b3a3bb027721adb3", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [1]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 6, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 107.2, "profit_loss": 310, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9e452019a0920de6`／Learning State `4355fddc8c04`</sub>
