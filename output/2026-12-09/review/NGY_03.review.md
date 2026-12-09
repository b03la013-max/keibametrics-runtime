# 2026-12-09 NGY_03 詳細反省（自動・実購入なし）

- 公式着順：9-8-3-7-2（上位3頭 [9, 8, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 4／2着 3／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_03.r2", "ticket_sha256": "8da9028a7acaac94453abe08c3bc7fc3bc229fefab7897c6212d57ca2bbbcb1d", "frozen_at": "2026-12-09T14:39:47.087709+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4970／損益 -1030／PFS 82.8%
- 参照：{"final_receipt_sha256": "d858b9c3a6383661c8c1ac56ca45a5a082396fce96057e31779a32460d2518c2", "result_receipt_sha256": "1ecdb0d8617ec33313eb57de21e0989031637189744d467de3b92bfc36e3976f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d335c14e3ddb0f8bb1e836d22c5d2a74a30b5cc557e0525f1004a05a0779e40e", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 4970, "pfs": 41.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T05:40:53.208660+00:00", "source_receipt_sha256": "805e4960674b4ca0dc06fa8a303497c1d598d602badc345344bc8ee04b4f5497", "signed_final_at": "2026-12-09T05:41:04.844272+00:00", "delivered_ticket_sha256": "63313c05c5acea50651e1c81efee859af0234b38bf804fd2f25b216cee58586c", "settled_ticket_sha256": "d858b9c3a6383661c8c1ac56ca45a5a082396fce96057e31779a32460d2518c2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 6, "SRI-L": 4, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スペクトリオン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 8, 3], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 82.8, "profit_loss": -1030, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 82.8, "tickets": 60, "payout": 4970} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a4c4ca56b153571c`／Learning State `6cb318eada69`</sub>
