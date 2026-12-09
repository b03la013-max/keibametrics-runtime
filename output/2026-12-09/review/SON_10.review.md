# 2026-12-09 SON_10 詳細反省（自動・実購入なし）

- 公式着順：8-6-10-3-4（上位3頭 [8, 6, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 6／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 580／損益 -1020／PFS 36.2%
- 参照：{"revision": "SON_10.r2", "ticket_sha256": "e9868f44a685624de03c19f472663e01b5f448e2b6a48524c44bf849ce47e307", "frozen_at": "2026-12-09T14:47:17.053865+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 51280／損益 45280／PFS 854.7%
- 参照：{"final_receipt_sha256": "0f05d3172e5dcf9e1889f830473a2045be581e613902f80065d13e4b2f506576", "result_receipt_sha256": "6cf97d1d916c0e1b0ce20cf6783e380b168c9ae8d10efaf64cafada74e655a19", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5369ed988e7243dea86cded60d4b33f09d2a336f46f76b59fa07dfa398117bcb", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 51280, "pfs": 356.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T05:48:22.331139+00:00", "source_receipt_sha256": "4e5a9c348d571f6118f2e140a974cd00fc7774ec660a3c68753ca047957a058d", "signed_final_at": "2026-12-09T05:48:34.556826+00:00", "delivered_ticket_sha256": "37902947170a9e4625a2aac2a5fd41307aa9c16e03db4396baa085da1d6af293", "settled_ticket_sha256": "0f05d3172e5dcf9e1889f830473a2045be581e613902f80065d13e4b2f506576"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 6, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 854.7, "profit_loss": 45280, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0ee0000dccee7ee0`／Learning State `f6ff3032b300`</sub>
