# 2026-12-23 SON_12 詳細反省（自動・実購入なし）

- 公式着順：10-3-6-1-8（上位3頭 [10, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 880／損益 180／PFS 125.7%
- 参照：{"revision": "SON_12.r2", "ticket_sha256": "33353004a9dc58c474f70f68e4be5108b606e874438de42778e33674ac8036be", "frozen_at": "2026-12-23T16:02:30.103401+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 8770／損益 5770／PFS 292.3%
- 参照：{"final_receipt_sha256": "7c5eed608248e362bbdeba178d9a90ae02c56b87002e1c43d3b093d3a66562a4", "result_receipt_sha256": "ad37bae3b40f714b57f2777e8fe916c64763a27396402713156b0a420f4e6326", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a36bc7639dc88609f1de63e53aa59322eb3fa870124754714b914e7cbda7dcc9", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 8770, "pfs": 66.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T07:05:23.796887+00:00", "source_receipt_sha256": "84b513e62803722a97f5c4a4ca27b9c1659e5c139c44e4887e9bfbb871299159", "signed_final_at": "2026-12-23T07:05:32.261246+00:00", "delivered_ticket_sha256": "d3bf7b8d9a615a0ce9fac978868edd3ce86072b1fdc4fc2b9ea191594b633129", "settled_ticket_sha256": "7c5eed608248e362bbdeba178d9a90ae02c56b87002e1c43d3b093d3a66562a4"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.034} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ヴァラール）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [10, 3, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 292.3, "profit_loss": 5770, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `387004c120831367`／Learning State `d4292dab3c08`</sub>
