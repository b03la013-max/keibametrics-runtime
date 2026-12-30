# 2026-12-30 SON_09 詳細反省（自動・実購入なし）

- 公式着順：8-3-12-2-10（上位3頭 [8, 3, 12]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 6／2着 3／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_09.r2", "ticket_sha256": "71405582364d32578a073dd4d07718f6a184d1ec27d9026a92f06611eb379582", "frozen_at": "2026-12-30T14:15:34.472553+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 250／損益 -5750／PFS 4.2%
- 参照：{"final_receipt_sha256": "038daff5070bb09307cf487bef7bf816a27f096b0d8c02da7359cc57ffb1bf18", "result_receipt_sha256": "958b1af08d23ce55f84fc0b0fdce3b0800e774c46ed94d6729a79ee1823e6702", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "680ee9fbe7fb4a399af46aef18f966de7efcfeffabb93a1afa0f8076ebd1635c", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 3900, "pfs": 27.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T05:23:08.514784+00:00", "source_receipt_sha256": "1b68f0937d2b0a138fa43d324f1ee4255ca3768e8d930aa928e8ce35efdb2063", "signed_final_at": "2026-12-30T05:23:17.260778+00:00", "delivered_ticket_sha256": "75ebc8d1d23241163f4e88c02e08227f3d89bb12c05ab66ba1c9e5f74a2de713", "settled_ticket_sha256": "038daff5070bb09307cf487bef7bf816a27f096b0d8c02da7359cc57ffb1bf18", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [9]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 4, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 3, 12], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 4.2, "profit_loss": -5750, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 4.2, "tickets": 60, "payout": 250} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7dbc2237b3182e99`／Learning State `bab0b7a9d52b`</sub>
