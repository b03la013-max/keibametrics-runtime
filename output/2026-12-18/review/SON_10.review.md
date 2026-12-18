# 2026-12-18 SON_10 詳細反省（自動・実購入なし）

- 公式着順：4-1-9-11-5（上位3頭 [4, 1, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 6；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 530／損益 -1070／PFS 33.1%
- 参照：{"revision": "SON_10.r2", "ticket_sha256": "1a68102dcad553247eb1b915ef718b5862a4b0fd6ebdc1b069f2315cbd801a6c", "frozen_at": "2026-12-18T14:47:14.820056+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2420／損益 -3580／PFS 40.3%
- 参照：{"final_receipt_sha256": "396304317754563c1fe239df824f32f4ee09847d8f862b43b26ec53d72e5d6d0", "result_receipt_sha256": "5f5f586e6c4c4f4c905654403d1b0b519fa8967b30a66ed24b98b1f15239f72c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "367011a4bf92412b8ee417a291c75e7ad952cc1163f87a229775bab9380aacf9", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 2420, "pfs": 15.5}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T06:18:08.370322+00:00", "source_receipt_sha256": "a67d4a918600530e814f4d906fb05ecb12befa82ad47598e629247335fce737b", "signed_final_at": "2026-12-18T06:18:22.476571+00:00", "delivered_ticket_sha256": "7265bcec86049dc0caa77b3c88cd74b7f7310244bc249048b1ed4a08f47df993", "settled_ticket_sha256": "396304317754563c1fe239df824f32f4ee09847d8f862b43b26ec53d72e5d6d0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 1, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 40.3, "profit_loss": -3580, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 40.3, "tickets": 60, "payout": 2420} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8fcad62bd1a02d97`／Learning State `62433faa88a4`</sub>
