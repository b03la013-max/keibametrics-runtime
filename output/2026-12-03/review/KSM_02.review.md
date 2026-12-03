# 2026-12-03 KSM_02 詳細反省（自動・実購入なし）

- 公式着順：2-5-3-7-10（上位3頭 [2, 5, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 False；Pair条件付き3着 True
- 投資 800／返還 0／払戻 2310／損益 1510／PFS 288.8%
- 参照：{"revision": "KSM_02.r2", "ticket_sha256": "ad894789019b5a4f4256f2f9a00c66156107e2ee4bf253d09c700ba4b47308d8", "frozen_at": "2026-12-03T10:15:05.551472+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5060／損益 -940／PFS 84.3%
- 参照：{"final_receipt_sha256": "8bd5c254890e758ea84fdf0bde155d42c909090dc668ccbf6dde23381ab18168", "result_receipt_sha256": "d206cbaa6206b3a39a4e3de43f8bcfddc4ea3321fd4c11ff5ca5bc7cbf5e27ef", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8d7cb50137c61a3b7a762d2ce4458869480d7d92198bdef01f7bf2c96b9170be", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 5060, "pfs": 35.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T01:50:02.411532+00:00", "source_receipt_sha256": "333fa8ab24e49b796f28b236747f976baa5b8d7e7ad8da806e6b6fbabbc34785", "signed_final_at": "2026-12-03T01:50:14.524312+00:00", "delivered_ticket_sha256": "39ea8cc1637ad5762f4ae69a144df8d7fb2c40c73ee61f050531ccec175f0d9f", "settled_ticket_sha256": "8bd5c254890e758ea84fdf0bde155d42c909090dc668ccbf6dde23381ab18168"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 84.3, "profit_loss": -940, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 84.3, "tickets": 60, "payout": 5060} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bb0f8b1acebdafa1`／Learning State `8128c3862e7a`</sub>
