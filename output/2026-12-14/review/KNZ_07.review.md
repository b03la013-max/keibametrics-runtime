# 2026-12-14 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：4-10-1-6-7（上位3頭 [4, 10, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 7；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "c1a8f2ecf9c8bb9179d50e6a02d646ae047037cfaa05e217ba27fe349012935d", "frozen_at": "2026-12-14T17:33:55.116942+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1500／損益 -1500／PFS 50.0%
- 参照：{"final_receipt_sha256": "b198afe58bcf22a2a8e26f27e5ca2267517e7b40ed189b62a74c4158692fe590", "result_receipt_sha256": "704909ea9c6e763ae0005906dca3681ffa5af1290d5e024a9855698d72dd387c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6c163ed8baf128493c612be65462a5d3c4b55df9903fa17ba42f03a45689e15a", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 9370, "pfs": 71.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T08:42:09.253881+00:00", "source_receipt_sha256": "295dbc483bf725f4c24f1c4b4bfaaef49d5923a754a05bbc837cba2578b158b2", "signed_final_at": "2026-12-14T08:42:21.367780+00:00", "delivered_ticket_sha256": "10f7e6d3844a39d4aa5399cf1d278a94b960e9f3566f01249c87cedb551675a7", "settled_ticket_sha256": "b198afe58bcf22a2a8e26f27e5ca2267517e7b40ed189b62a74c4158692fe590"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 10, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 50.0, "profit_loss": -1500, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 50.0, "tickets": 30, "payout": 1500} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cbeed398ab4c7aea`／Learning State `02211f0f6997`</sub>
