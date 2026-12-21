# 2026-12-21 URW_01 詳細反省（自動・実購入なし）

- 公式着順：1-10-5-2-3（上位3頭 [1, 10, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 11；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 300／返還 400／払戻 0／損益 -300／PFS 0.0%
- 参照：{"revision": "URW_01.r2", "ticket_sha256": "921fe7c976130895c744cf5f2c4d4b7cd7909b9ea38f7392719cb17549ba8345", "frozen_at": "2026-12-21T11:37:20.986022+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1900／返還 4100／払戻 830／損益 -1070／PFS 43.7%
- 参照：{"final_receipt_sha256": "5d64aa1e45229656b5f9c5f96daf9b07bddab1321977fe4b5df7270b28ae10e5", "result_receipt_sha256": "040866b0270e30ef4d11a98c5da1a56691215fd1679d18dffa38f1038936acf2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "43258677ff69c267ec0ba85cf5f9ebe0921d9e3b30e7d93b36531ce136e4c4b9", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 7400, "effective_invest": 7000, "payout": 32720, "pfs": 467.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-21T02:40:50.279473+00:00", "source_receipt_sha256": "acef78c8dac9d572930ab659dd2f8ffe627bc56a8edd3481566108a7ecf595b5", "signed_final_at": "2026-12-21T02:41:04.188632+00:00", "delivered_ticket_sha256": "2b394ff9b6ca5e35ada6d8d8ea170042bed357d8d3fa4de3ea9c42916ab92389", "settled_ticket_sha256": "5d64aa1e45229656b5f9c5f96daf9b07bddab1321977fe4b5df7270b28ae10e5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [6]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 10, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 43.7, "profit_loss": -1070, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 43.7, "tickets": 60, "payout": 830} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7533082f783e7877`／Learning State `75d306e6e877`</sub>
