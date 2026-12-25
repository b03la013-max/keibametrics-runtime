# 2026-12-25 OHI_03 詳細反省（自動・実購入なし）

- 公式着順：6-8-5-3-4（上位3頭 [6, 8, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1030／損益 330／PFS 147.1%
- 参照：{"revision": "OHI_03.r2", "ticket_sha256": "99a51811fd6acfaf73c0cab1652e647303ba40ef15475ce5095cf418386cae58", "frozen_at": "2026-12-25T15:22:20.717208+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 3510／損益 510／PFS 117.0%
- 参照：{"final_receipt_sha256": "483e3490af8f3a4e4a550bc74ffa3cce0b2678a7f0168bdaad3eccb45d899245", "result_receipt_sha256": "fcda3521d8e539547ac8dc817789f93923398d949b5d688c79cb839191e2462f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b9e611e69b6efabcd6a7d51fef6bf884a6f7d0456571b24d0e2c71d3ff426a8d", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 2670, "pfs": 29.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T06:24:36.813678+00:00", "source_receipt_sha256": "334677aa69cdd4a1bcf34a7a8c576603688777b8e509b5be2fe0eac31d5c37ba", "signed_final_at": "2026-12-25T06:24:48.580836+00:00", "delivered_ticket_sha256": "8f2e2cec16507d08a0d470d75482b95f50a00e28d9ae868ddbadb3b67ad5d7c3", "settled_ticket_sha256": "483e3490af8f3a4e4a550bc74ffa3cce0b2678a7f0168bdaad3eccb45d899245", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [7]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 8, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 117.0, "profit_loss": 510, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `6c87daa675094f7f`／Learning State `730becf76ff4`</sub>
