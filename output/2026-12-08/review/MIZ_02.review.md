# 2026-12-08 MIZ_02 詳細反省（自動・実購入なし）

- 公式着順：10-8-2-7-4（上位3頭 [10, 8, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 3／2着 2／3着 5；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_02.r2", "ticket_sha256": "3fb7837a67b311399a099087eae7d960cfc8cf3c7d6fde5af564d7f064e983c9", "frozen_at": "2026-12-08T10:22:17.576465+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1870／損益 -4130／PFS 31.2%
- 参照：{"final_receipt_sha256": "b97cf221b2c6aaee158d74a9c4de3e80e87489909474d0e0a9f9d109ce4184c2", "result_receipt_sha256": "59e04b1527bf2601358e5ae99b14754c289ff4f8825e37681a461d1b4364f930", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1afe78e59a806b87442725b0d1369ff4005767dff19ff7f1f0b2aa5078f6bc60", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 1870, "pfs": 15.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T01:24:34.249627+00:00", "source_receipt_sha256": "2ac5af52af9f135a16b46d085ca5901b8657ec9c44ef431eb0a0b15dc5ce4bdc", "signed_final_at": "2026-12-08T01:24:46.881495+00:00", "delivered_ticket_sha256": "68257d348a5110957bdca98cf0ceca14ab6dc45e38958821e4b2e6e7f31b6708", "settled_ticket_sha256": "b97cf221b2c6aaee158d74a9c4de3e80e87489909474d0e0a9f9d109ce4184c2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [9]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 8, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 31.2, "profit_loss": -4130, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 31.2, "tickets": 60, "payout": 1870} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c899d9f51cd62c9f`／Learning State `842a60a59ebf`</sub>
