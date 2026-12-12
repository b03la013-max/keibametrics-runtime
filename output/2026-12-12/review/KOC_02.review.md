# 2026-12-12 KOC_02 詳細反省（自動・実購入なし）

- 公式着順：8-1-2-3-9（上位3頭 [8, 1, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 500／損益 -1100／PFS 31.2%
- 参照：{"revision": "KOC_02.r2", "ticket_sha256": "30a16f4590127bebd455fe03d4f370675e79cc8ed2893045a53bd945b9313413", "frozen_at": "2026-12-12T14:50:07.988450+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 500／損益 -2500／PFS 16.7%
- 参照：{"final_receipt_sha256": "52c5f4d600cdb320a57d39546fc2d7082f263b7063d2cc90b41b9798a5da70c2", "result_receipt_sha256": "02a84cbf73f0d1c018510a7c48005f4ad8628e233d14dd8deee9413df5b31c8f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "49eeaf00adc161ff4dbcfbcbdb7c45a4fad10fe6d53911f55866ac84d7031aff", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 4050, "pfs": 38.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-12T05:53:24.904108+00:00", "source_receipt_sha256": "8467a86017ad587e691f9bdb06aed43f6fec1bc714873adae3ea57d365f9e576", "signed_final_at": "2026-12-12T05:53:35.908226+00:00", "delivered_ticket_sha256": "ad607b7cf8059a170b8c9a183fe1866365922432f2be1be6f86c142b14b4ecff", "settled_ticket_sha256": "52c5f4d600cdb320a57d39546fc2d7082f263b7063d2cc90b41b9798a5da70c2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 3, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 1, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 16.7, "profit_loss": -2500, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 16.7, "tickets": 30, "payout": 500} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5b9bc172f092e0f6`／Learning State `e4d18a94f29a`</sub>
