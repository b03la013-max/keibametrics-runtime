# 2026-12-31 KSM_11 詳細反省（自動・実購入なし）

- 公式着順：4-6-8-3-2（上位3頭 [4, 6, 8]）
- 距離帯：LONG(>2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1220／損益 520／PFS 174.3%
- 参照：{"revision": "KSM_11.r2", "ticket_sha256": "aaec86332b6a5eb0fba461887ffdf0bc1f0817dbc3114571f6b89e5f5ea3cacf", "frozen_at": "2026-12-31T15:22:20.539674+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 3000／損益 -3000／PFS 50.0%
- 参照：{"final_receipt_sha256": "5ebe6ab8bc726edebeeb588da2100641a7b911398798a29611674152d22f4982", "result_receipt_sha256": "59ea4d14265ca02947e7057ba761481def187c20964a0228fcfaa7dfbd06953e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "94d63a98c65faf4c1c4f459a2098ce0162c6da9f94d4e4743a7d7a57178e5544", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3000, "pfs": 22.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T06:24:24.349954+00:00", "source_receipt_sha256": "ca30d472e962dda77d97b41c46e2d33ad8820f290e8699080ad012598480474d", "signed_final_at": "2026-12-31T06:24:33.375362+00:00", "delivered_ticket_sha256": "c971fe9422f9d2e44f38673d6035119f0ca767f47d0a0e90303cc36c9e4e03c0", "settled_ticket_sha256": "5ebe6ab8bc726edebeeb588da2100641a7b911398798a29611674152d22f4982", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 6, "HPI-L": 3}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（エイシンガウディ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 6, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 50.0, "profit_loss": -3000, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 50.0, "tickets": 60, "payout": 3000} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f195f7b6995ffd5f`／Learning State `1de29c53a22b`</sub>
