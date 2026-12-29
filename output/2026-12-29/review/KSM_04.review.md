# 2026-12-29 KSM_04 詳細反省（自動・実購入なし）

- 公式着順：5-2-7-1-8（上位3頭 [5, 2, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 290／損益 -410／PFS 41.4%
- 参照：{"revision": "KSM_04.r2", "ticket_sha256": "7c817ccc32da8d80299a1e3ec52e80d1f19eabeb6b8556c5487aff2f8303debb", "frozen_at": "2026-12-29T11:44:55.410187+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 820／損益 -5180／PFS 13.7%
- 参照：{"final_receipt_sha256": "81b2f4dd15c4f1306c0deec98035e2f3ea3576199ca52f1188c5d6e67bf0ac0d", "result_receipt_sha256": "9125c256fbe645b2a49dcc7eca0395e10d9de5cd20a9410944f0f9e2506ee3af", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f2361b8cbc152002a947834a11beb839a8d28229b2f6c6da28821a73eb9d31f9", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 820, "pfs": 7.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T02:54:42.487141+00:00", "source_receipt_sha256": "61b2d443d9f7845288bb007afab07ca9a5eef92a5528f24d0d4367953e9aec60", "signed_final_at": "2026-12-29T02:54:54.653464+00:00", "delivered_ticket_sha256": "f14b935877114f6b355b47d5e4a365dbb30c5dd9eaed672d2a6b52774afdb9fd", "settled_ticket_sha256": "81b2f4dd15c4f1306c0deec98035e2f3ea3576199ca52f1188c5d6e67bf0ac0d", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 2, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 13.7, "profit_loss": -5180, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.7, "tickets": 60, "payout": 820} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f3a43d6de2cb4eb6`／Learning State `8d221360c2ce`</sub>
