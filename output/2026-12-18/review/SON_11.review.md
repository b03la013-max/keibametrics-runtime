# 2026-12-18 SON_11 詳細反省（自動・実購入なし）

- 公式着順：12-9-6-3-5（上位3頭 [12, 9, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 10／2着 1／3着 11；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_11.r2", "ticket_sha256": "bb390ea5e6a5f2912f7ab58d5fc7025a8df98d2c98ddd646cc0fd586fac8b6d5", "frozen_at": "2026-12-18T15:18:29.292156+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 840／損益 -5160／PFS 14.0%
- 参照：{"final_receipt_sha256": "d4c1e23734f04518a629ccaf022021c702b2b19971f8746c6924c43230c2a97d", "result_receipt_sha256": "32b21291c7ece0a847bec290e5562fe971e6a11beb13e0ccb84414f7c9147320", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "16504355a635384533113d3fd8f51c866497533fe511b12ae9ceb5aed210c383", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 4780, "pfs": 30.6}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T06:52:08.084850+00:00", "source_receipt_sha256": "3c44449246a277f77c228c5d9d9c8c6a4d5a0d1980786d52d1a041d5c530bf65", "signed_final_at": "2026-12-18T06:52:22.399560+00:00", "delivered_ticket_sha256": "aa5d6e9f1a2680b691a27018d65529e4bbc8c20e5f6dfc53ed01c4696d3305e1", "settled_ticket_sha256": "d4c1e23734f04518a629ccaf022021c702b2b19971f8746c6924c43230c2a97d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 9, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 14.0, "profit_loss": -5160, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 14.0, "tickets": 60, "payout": 840} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `abe25df115a2a249`／Learning State `ab3a924f3570`</sub>
