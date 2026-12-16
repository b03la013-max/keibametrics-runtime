# 2026-12-16 KAW_11 詳細反省（自動・実購入なし）

- 公式着順：5-13-4-10-3（上位3頭 [5, 13, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 1／3着 7；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 10360／損益 9460／PFS 1151.1%
- 参照：{"revision": "KAW_11.r2", "ticket_sha256": "b4466831709209a6ae889af295b060fc15b429fbfa6fbdd6e2d077ff0ddcefe5", "frozen_at": "2026-12-16T19:27:01.748399+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1690／損益 -1310／PFS 56.3%
- 参照：{"final_receipt_sha256": "ed41b901fb07b8732ce94c8188c7324e61d7e23bedd9d4eddeee127a67ce729c", "result_receipt_sha256": "855306d59b0bfd2339e6444a7daca54eee1e4d6cdf472af5f0c005e1225b48d3", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f576108f88bd3d843d8c6525464499242d0de9647fcb34a9e299fd993de84fc9", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 64980, "pfs": 361.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T10:30:23.947950+00:00", "source_receipt_sha256": "3d7a511f27eafac67c7557e053823b1e85a509ed2c350b84651a6bfb7eac704c", "signed_final_at": "2026-12-16T10:30:41.462410+00:00", "delivered_ticket_sha256": "17692182bc8dcdd2602f72cfc016baf422bcfa5a6cc2dfebceba01cbb1eb6f3c", "settled_ticket_sha256": "ed41b901fb07b8732ce94c8188c7324e61d7e23bedd9d4eddeee127a67ce729c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 2, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.005} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補6頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 13, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 56.3, "profit_loss": -1310, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 56.3, "tickets": 30, "payout": 1690} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a9ccbc91c40ebf21`／Learning State `2e161413255e`</sub>
