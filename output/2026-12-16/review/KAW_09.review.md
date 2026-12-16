# 2026-12-16 KAW_09 詳細反省（自動・実購入なし）

- 公式着順：1-12-6-7-8（上位3頭 [1, 12, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 8；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_09.r2", "ticket_sha256": "bf780c987008e23d79a7f36e31d5a6e0fb326109fbf6712271d1c10421d8dea4", "frozen_at": "2026-12-16T18:12:23.182560+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 600／損益 -2400／PFS 20.0%
- 参照：{"final_receipt_sha256": "904e27690c86dd9e7c3cf81a1f4cc92ef9357cf4d6dcf5ef0ef66bc479942606", "result_receipt_sha256": "f782e0099a10c6f725d23a4be149ddb218936a61aac789260e0e52a4d7c4f643", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4892c757f4e318bdf653b91bfef6bfc477db86b2f326c9ef9d011eabda662a89", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 4060, "pfs": 26.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T09:15:45.579164+00:00", "source_receipt_sha256": "fe3b779488212dab1b70ef81602fb846ca990036144b69fc55ca465141cc71d7", "signed_final_at": "2026-12-16T09:16:00.687454+00:00", "delivered_ticket_sha256": "3e3aa222bc6390dc3b968e98dc4e2cbec0ce0781abf46a2cc63e2c51357c090e", "settled_ticket_sha256": "904e27690c86dd9e7c3cf81a1f4cc92ef9357cf4d6dcf5ef0ef66bc479942606"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 1, "T3I-L": 3, "HPI-L": 4}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補7頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 12, 6], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAI |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 20.0, "profit_loss": -2400, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 20.0, "tickets": 30, "payout": 600} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a93bb9c7b0a590ff`／Learning State `23437eecdb55`</sub>
