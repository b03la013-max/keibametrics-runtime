# 2027-01-01 KOC_04 詳細反省（自動・実購入なし）

- 公式着順：9-3-1-4-8（上位3頭 [9, 3, 1]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 440／損益 -260／PFS 62.9%
- 参照：{"revision": "KOC_04.r2", "ticket_sha256": "9cc9fbd0b1a0e989981ec8a1850b62b079d10e21c865e639d12e578fb11dcf73", "frozen_at": "2027-01-01T13:47:17.123976+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1430／損益 -4570／PFS 23.8%
- 参照：{"final_receipt_sha256": "55828667dba5dc8964fff7bc5966c0fff107da589486a65104f362666f1e8372", "result_receipt_sha256": "9c899ef238f898152826de61939041060af3bc3e489a836569a9ae6ac3703a77", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b330316a07e7e9a8d2180c552f5aeeb77ce3d5ff9805b686b0779cd6fee44473", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 1430, "pfs": 13.6}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T04:49:21.534821+00:00", "source_receipt_sha256": "c6e21cd7d78b5b50a8d179c0b2f6e81ed43bdffe3d264fac8bf0cf406ed148cd", "signed_final_at": "2027-01-01T04:49:28.596671+00:00", "delivered_ticket_sha256": "af6c9ccb6fe05ab7774b317a921fa9d6e0057f0cbc50534d9a4d88c2dba22e62", "settled_ticket_sha256": "55828667dba5dc8964fff7bc5966c0fff107da589486a65104f362666f1e8372", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [6]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（トーアウィリアム）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 3, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 23.8, "profit_loss": -4570, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.8, "tickets": 60, "payout": 1430} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c417aa3aa702e3ed`／Learning State `c68367edf701`</sub>
