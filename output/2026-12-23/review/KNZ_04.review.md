# 2026-12-23 KNZ_04 詳細反省（自動・実購入なし）

- 公式着順：1-8-5-2-4（上位3頭 [1, 8, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 100／損益 -600／PFS 14.3%
- 参照：{"revision": "KNZ_04.r2", "ticket_sha256": "dce39488034d29167b86c7cb4da13e6699c44c17c0827dd63f64237208bd8053", "frozen_at": "2026-12-23T13:22:11.762876+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 720／損益 -2280／PFS 24.0%
- 参照：{"final_receipt_sha256": "b3a60c1524d518eb751aed2b501784132d1ddf1daa8e35d35808d6f75019607a", "result_receipt_sha256": "eda5186c9818d828bda1c4b8803102afd5464b3343b66e17c002cdca0b242078", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f189c2f2e1841a6355c30d26562ef70d363e80315e641a9036094a0edb903fd6", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 2260, "pfs": 18.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T04:43:08.010320+00:00", "source_receipt_sha256": "0085b1d4624257744e6136ee159de21469ee4f98f409b5079af1815e2e030ac6", "signed_final_at": "2026-12-23T04:43:16.672672+00:00", "delivered_ticket_sha256": "3e873273f7842b268f1b35d1b4119a5dfcc01ed882e6101bfd7eca8f20dad521", "settled_ticket_sha256": "b3a60c1524d518eb751aed2b501784132d1ddf1daa8e35d35808d6f75019607a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [10]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 8, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 24.0, "profit_loss": -2280, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 24.0, "tickets": 30, "payout": 720} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2be80182be831af0`／Learning State `3727b95056ff`</sub>
