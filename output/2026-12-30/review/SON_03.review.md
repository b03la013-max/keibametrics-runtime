# 2026-12-30 SON_03 詳細反省（自動・実購入なし）

- 公式着順：7-2-6-4-5（上位3頭 [7, 2, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 3480／損益 1880／PFS 217.5%
- 参照：{"revision": "SON_03.r2", "ticket_sha256": "bd4c1f5c13e4c65e29480a9a274353baddeab0e19ccd0f95db01303658713c76", "frozen_at": "2026-12-30T10:56:39.376231+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 400／損益 -5600／PFS 6.7%
- 参照：{"final_receipt_sha256": "a5f83a9c97d01847aecb3cc69cf35742aef900adb41a9d2facdd4ad733a956c4", "result_receipt_sha256": "82bcd47f070e8fa1135686c6bc62897d6678a237bd34068358ae7b79eedc731c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3b6148bb86f5827c60dea48ed6a79b98cfae8d13399b6690ee48732d021d0142", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 2560, "pfs": 24.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T01:58:22.005764+00:00", "source_receipt_sha256": "478ba1235c6b6e70755adb05c841d9c08c3c5f0e7ae7fd59d4e1c3f0b28e1b82", "signed_final_at": "2026-12-30T01:58:28.494805+00:00", "delivered_ticket_sha256": "bc080fd66f9e6a33aa56ad2d740f3b4183be255a41f1e34951d947b07f0b5538", "settled_ticket_sha256": "a5f83a9c97d01847aecb3cc69cf35742aef900adb41a9d2facdd4ad733a956c4", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.108} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ピーチクパーチク）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 2, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 6.7, "profit_loss": -5600, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 6.7, "tickets": 60, "payout": 400} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `06c7b85717537096`／Learning State `3b850b7590a6`</sub>
