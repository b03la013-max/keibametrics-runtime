# 2026-12-06 SAG_01 詳細反省（自動・実購入なし）

- 公式着順：6-7-8-1-4（上位3頭 [6, 7, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 7／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_01.r2", "ticket_sha256": "c4c529fd1448f28b68706a4805fac9d4098ff8130c430399b04f7c22b6e67c34", "frozen_at": "2026-12-06T14:30:11.820515+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 3660／損益 -2340／PFS 61.0%
- 参照：{"final_receipt_sha256": "05f1ca4183d1822f56b01371a55929d389e8c168229f9055d1c8539a99117aba", "result_receipt_sha256": "072dcef4ad6b7f5c1684d217cc4011cdc9fc600870207473b539db78575f9c79", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2dcaae1168958c3fc04c96ddb935168b30e2c8772c5404debe23199cf588e013", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 10960, "pfs": 104.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-06T05:34:30.820108+00:00", "source_receipt_sha256": "6790d91b916e1e34812bff531260065288740a6adba29acd13b5262b5dc0dd49", "signed_final_at": "2026-12-06T05:34:41.159533+00:00", "delivered_ticket_sha256": "9b4043111a5661ab3551dec6f4eacde21056a338ddfe665926bcffd5e4de01a6", "settled_ticket_sha256": "05f1ca4183d1822f56b01371a55929d389e8c168229f9055d1c8539a99117aba"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 61.0, "profit_loss": -2340, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 61.0, "tickets": 60, "payout": 3660} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5a7026ed7ecee247`／Learning State `763165821c20`</sub>
