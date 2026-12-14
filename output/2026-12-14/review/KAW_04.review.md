# 2026-12-14 KAW_04 詳細反省（自動・実購入なし）

- 公式着順：5-4-7-8-3（上位3頭 [5, 4, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 8；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_04.r2", "ticket_sha256": "4df400880c8104b68a2def3b6534068e28f80911d16ef1a5f7a00e6a6f5ebecd", "frozen_at": "2026-12-14T15:54:54.378484+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1070／損益 -1930／PFS 35.7%
- 参照：{"final_receipt_sha256": "e9bb28b18b372ae6b4cdda6ea72517d46522448f532ecd37dd7bd013edd72289", "result_receipt_sha256": "46a793e709a3e4c0b8d824299c2e329fb56f36b3ee5ce428ec23ad95038d70ba", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "25cc77ec4ef7aa615ed0d2ea68e2f7f7fd6eedc8c5328a55436dc8dbcc26dfca", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 11280, "pfs": 107.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T07:08:07.558203+00:00", "source_receipt_sha256": "5c93f9df124476f92539c7a311d9b02b0e1acb3d1310c8033ad7f7e5944e66a3", "signed_final_at": "2026-12-14T07:08:15.528902+00:00", "delivered_ticket_sha256": "3f60dc7acccca662bab67f774e23cff25d32889e5a89c2fbb839db047d30fc5f", "settled_ticket_sha256": "e9bb28b18b372ae6b4cdda6ea72517d46522448f532ecd37dd7bd013edd72289"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 3, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（エレファントノーズ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 4, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 35.7, "profit_loss": -1930, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 35.7, "tickets": 30, "payout": 1070} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d292530fd1bc6b0a`／Learning State `ba36242ced81`</sub>
