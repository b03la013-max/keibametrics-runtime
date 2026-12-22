# 2026-12-22 SON_11 詳細反省（自動・実購入なし）

- 公式着順：3-6-4-5-1（上位3頭 [3, 6, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 590／損益 -210／PFS 73.8%
- 参照：{"revision": "SON_11.r2", "ticket_sha256": "4d8c26335b0e631bd326ba9aac5613e2d622fdc5014a89abcf9d447099492929", "frozen_at": "2026-12-22T15:28:23.403699+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 680／損益 -5320／PFS 11.3%
- 参照：{"final_receipt_sha256": "169a1c8a0dd3d06b90aa50d5af31cac30031414a3ee9d06db213cc4cbe48251e", "result_receipt_sha256": "2f07dd6c195d7b93ff641610c0bc7f2ec7db9b9644fd7291255203b8aa5d6871", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "314407af66e49ae14da1fc53f1658cab7604bab07586f5fdb7c203cdb550f0f4", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 680, "pfs": 4.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T06:30:34.779800+00:00", "source_receipt_sha256": "f89aa066f88b92f0bf0b3292a8be8830fdcee22a4703514ce6944ebb534ff09d", "signed_final_at": "2026-12-22T06:30:45.012876+00:00", "delivered_ticket_sha256": "179a4cb00298843977e0192438cb32923003620fadec37cc64d7a0f8d7b5d1b7", "settled_ticket_sha256": "169a1c8a0dd3d06b90aa50d5af31cac30031414a3ee9d06db213cc4cbe48251e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 6, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 11.3, "profit_loss": -5320, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 11.3, "tickets": 60, "payout": 680} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `67ade988d6054dc7`／Learning State `ea4720aebe00`</sub>
