# 2026-12-03 OHI_04 詳細反省（自動・実購入なし）

- 公式着順：2-1-4-5-3（上位3頭 [2, 1, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 600／返還 0／払戻 570／損益 -30／PFS 95.0%
- 参照：{"revision": "OHI_04.r2", "ticket_sha256": "61fbaa6e344a7532dddf92cdef85b7fae6c4c2e32acb06e046a5a5611f248837", "frozen_at": "2026-12-03T15:22:12.307579+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 5900／返還 0／払戻 760／損益 -5140／PFS 12.9%
- 参照：{"final_receipt_sha256": "ed65e99989a53be52b4a9e6d6e4e020bebc05c8be844e03bfe3ffcceeb05ce7e", "result_receipt_sha256": "51f735ebf180e6e61626cfade5b807de90b3891bea75f10421d9a0e430292ec8", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "adda1853f4abb6fa0bf15a6fab77cea3dd7d2a770f031e55d77bfe671a2b5176", "signed_final_ticket_count": 48, "signed_final_total_investment": 4800, "signed_final_settlement": {"invest": 4800, "refund": 0, "effective_invest": 4800, "payout": 760, "pfs": 15.8}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T06:59:18.793977+00:00", "source_receipt_sha256": "bc88e1450dd2660d0fa01b20ce4ec2e69d8982708cb209756c9d52a76ab8a50f", "signed_final_at": "2026-12-03T06:59:27.707507+00:00", "delivered_ticket_sha256": "7dd2e53c1b0098b3768e105ecd1bd9045f57f36bed82f3786944dffeb72d4bbc", "settled_ticket_sha256": "ed65e99989a53be52b4a9e6d6e4e020bebc05c8be844e03bfe3ffcceeb05ce7e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 1, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 12.9, "profit_loss": -5140, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 59} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 12.9, "tickets": 59, "payout": 760} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `4bc7612604994bbe`／Learning State `812066d38591`</sub>
