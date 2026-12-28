# 2026-12-28 KSM_11 詳細反省（自動・実購入なし）

- 公式着順：6-2-5-7-8（上位3頭 [6, 2, 5]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 8／2着 4／3着 7；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_11.r2", "ticket_sha256": "3b40b070610779b05b51957e75485e0d81eab8d3bd307ec78de7c6a15e07b13f", "frozen_at": "2026-12-28T14:57:22.234902+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2510／損益 -3490／PFS 41.8%
- 参照：{"final_receipt_sha256": "bbd06a126c8a94e139b545c90c8e13ca6a6a50387f02dd4967ef09d6174a4932", "result_receipt_sha256": "be40b4cf9f2990d5543e67fdd01a5e09d926507f08678a8e7a91c241772c89cb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4ec2c99e5517a41a6c56cd244be19a9c5f25c1f3ee146ed58c18eced9e2ca6a0", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 26770, "pfs": 255.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-28T06:02:36.605454+00:00", "source_receipt_sha256": "5b10dd651b3e98db118cf606073d775b588c4557d66acfd73f4ef9fd3d1b36c5", "signed_final_at": "2026-12-28T06:02:48.967884+00:00", "delivered_ticket_sha256": "b06f7508889dde98cfad672af0fecb9ffb9cfe99717f8c92060d40a90e3cb37f", "settled_ticket_sha256": "bbd06a126c8a94e139b545c90c8e13ca6a6a50387f02dd4967ef09d6174a4932", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 1, "HPI-L": 7}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 2, 5], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 41.8, "profit_loss": -3490, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 41.8, "tickets": 60, "payout": 2510} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0ede8fecc8720ba8`／Learning State `dea2626cad14`</sub>
