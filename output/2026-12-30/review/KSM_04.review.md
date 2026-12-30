# 2026-12-30 KSM_04 詳細反省（自動・実購入なし）

- 公式着順：3-1-5-4-7（上位3頭 [3, 1, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 0／払戻 200／損益 -600／PFS 25.0%
- 参照：{"revision": "KSM_04.r2", "ticket_sha256": "30452cee602d227329496a1fc74a8873d6e87b827fcd35b9d450a0d1e5004fc9", "frozen_at": "2026-12-30T11:17:17.430633+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1200／損益 -4800／PFS 20.0%
- 参照：{"final_receipt_sha256": "2de6bb0019165bed5f989cfb3d9de6e397764f87b419b92b070ec6446e7ecc86", "result_receipt_sha256": "1c2d59104bd3efd0ecc4a067f79059c202fbd8d290757367320cec9553609d61", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "268bde2fc8de1165560c9d5282a0449fa04d6e5523990b23af25e4f24707f76e", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 1200, "pfs": 10.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T02:20:22.089499+00:00", "source_receipt_sha256": "619d0dccb59c659fe495d7479d3e856efb10dc7a69ef91c97d96e8bf83cc8e95", "signed_final_at": "2026-12-30T02:20:29.636864+00:00", "delivered_ticket_sha256": "bcbf744686c7cb70b2ac66934baffd846a776b79ce0bab409d91fbb6b7de762a", "settled_ticket_sha256": "2de6bb0019165bed5f989cfb3d9de6e397764f87b419b92b070ec6446e7ecc86", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 1, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（アジュアカレンツ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 1, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 20.0, "profit_loss": -4800, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 20.0, "tickets": 60, "payout": 1200} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2c64bf10938325b9`／Learning State `8f0a5fdc85b4`</sub>
