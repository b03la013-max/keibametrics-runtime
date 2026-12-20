# 2026-12-20 SAG_04 詳細反省（自動・実購入なし）

- 公式着順：2-8-1-3-4（上位3頭 [2, 8, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 7／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 120／損益 -680／PFS 15.0%
- 参照：{"revision": "SAG_04.r2", "ticket_sha256": "8464c2e89a287e03f982a4e96b6e6da958a89b26c3a808b2bffc55d7e174ac08", "frozen_at": "2026-12-20T16:12:10.056333+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1010／損益 -4990／PFS 16.8%
- 参照：{"final_receipt_sha256": "d441be91272bded64bc1d9fcf614ff1f3fcb3771a8519a47e5cc10d6988b348f", "result_receipt_sha256": "08c7e2e4fd4090c23d51788b6cce7038239ad08c2760a81c3d572ca56bc02bad", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d420018591e5fd97bd01413180cb03ea9954b6dc7a34bf2c7b24eb33b3f08985", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 1010, "pfs": 9.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-20T07:19:09.373777+00:00", "source_receipt_sha256": "cc1c618b9c700d9fd250f764075c8bda3caf6ed3a4690163061e640685298ef0", "signed_final_at": "2026-12-20T07:19:22.020795+00:00", "delivered_ticket_sha256": "04a5da9133047c8b544eb303288bdc28e44b97b77d75840d2336ff13a051d0b6", "settled_ticket_sha256": "d441be91272bded64bc1d9fcf614ff1f3fcb3771a8519a47e5cc10d6988b348f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 8, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 16.8, "profit_loss": -4990, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 16.8, "tickets": 60, "payout": 1010} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a6a6726a2e7eb2b7`／Learning State `3d13fa196e37`</sub>
