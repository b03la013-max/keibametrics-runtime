# 2026-12-23 NGY_06 詳細反省（自動・実購入なし）

- 公式着順：5-7-4-6-3（上位3頭 [5, 7, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 700／損益 0／PFS 100.0%
- 参照：{"revision": "NGY_06.r2", "ticket_sha256": "655619967b4d9e686a4230705cd52c283fe9934b8ae5b208c7bb387a8666f5e0", "frozen_at": "2026-12-23T16:52:52.003755+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 2990／損益 -10／PFS 99.7%
- 参照：{"final_receipt_sha256": "2aaedcc1cc041846f5b31e28a808b26f8c7cf0268f0cd83613ec35832b23440c", "result_receipt_sha256": "c8a2788ba74debd05f797529ce6a636db3bcdc2a883e8beb23d6aa267c51bd9e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f16b9532e0d266f298dfae561634ffa85c50bd038fff8ebebc4b1c829912792d", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 2990, "pfs": 24.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T08:14:08.212607+00:00", "source_receipt_sha256": "8c8f1344c66167f61df4987f0a423771ad330c0a3cb91eb63e87e6dbadb953f4", "signed_final_at": "2026-12-23T08:14:15.887958+00:00", "delivered_ticket_sha256": "dcf3212ff948732b7ae3b267db9614439804d9dae2d1917750ec9a21d1a772c8", "settled_ticket_sha256": "2aaedcc1cc041846f5b31e28a808b26f8c7cf0268f0cd83613ec35832b23440c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 7, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 99.7, "profit_loss": -10, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 99.7, "tickets": 30, "payout": 2990} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `03f8146d1a52327b`／Learning State `3709a5e21ca3`</sub>
