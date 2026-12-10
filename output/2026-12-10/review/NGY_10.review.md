# 2026-12-10 NGY_10 詳細反省（自動・実購入なし）

- 公式着順：9-7-6-5-2（上位3頭 [9, 7, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 2／3着 8；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 600／返還 100／払戻 0／損益 -600／PFS 0.0%
- 参照：{"revision": "NGY_10.r2", "ticket_sha256": "8c8d1dcf8a4ebd884987097f8033b4851fe5704a69dc9dbaced56ba8ad17f637", "frozen_at": "2026-12-10T18:44:34.429593+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 700／損益 -2300／PFS 23.3%
- 参照：{"final_receipt_sha256": "e05198d39f216f8091bac6b732733ad6883cacf3e44e2aea7b8d902755db0b28", "result_receipt_sha256": "a3bd0a814dbdebb6418b54b84eaffa2dc1e36543907eb02481dc881681c3cbfe", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0aef429e9085e9bcdcecff76c6d3de61db0473eb996ce9cd595377ef669e8540", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 1500, "effective_invest": 11700, "payout": 6370, "pfs": 54.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T09:47:36.618401+00:00", "source_receipt_sha256": "6459ee5ff41301ce0c07aa4e07bbc2b91e686fa2d90265537df8dd24e8ea8eaa", "signed_final_at": "2026-12-10T09:47:45.692809+00:00", "delivered_ticket_sha256": "ac5681bac69974e5dc149c0233c0ccd9ef4b59b0163f25e2d4d8418049e546e7", "settled_ticket_sha256": "e05198d39f216f8091bac6b732733ad6883cacf3e44e2aea7b8d902755db0b28"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.076} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 7, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 23.3, "profit_loss": -2300, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.3, "tickets": 30, "payout": 700} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `158e21c9953ae404`／Learning State `7b1633b9495b`</sub>
