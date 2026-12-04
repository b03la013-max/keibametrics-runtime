# 2026-12-04 SON_02 詳細反省（自動・実購入なし）

- 公式着順：2-5-4-1-3（上位3頭 [2, 5, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 600／返還 0／払戻 270／損益 -330／PFS 45.0%
- 参照：{"revision": "SON_02.r2", "ticket_sha256": "832819aa4c26724942a36fb165badd3dab4865b57ec49486c8f67c25977a3ddd", "frozen_at": "2026-12-04T10:25:12.888089+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 4／3着 1；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1790／損益 -4210／PFS 29.8%
- 参照：{"final_receipt_sha256": "0188255f745f3a1dc2bc5edb49140662f5fc49c8161ae716e584760abf32b473", "result_receipt_sha256": "1bdaf2842cf837937208ecd6f8fb91a42745eba919e7576b8a48cf09aaf79d71", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "89fe20a0edb28ae46db3adfcfd3fd011746578e79270d686860e91dae23829d7", "signed_final_ticket_count": 48, "signed_final_total_investment": 4800, "signed_final_settlement": {"invest": 4800, "refund": 0, "effective_invest": 4800, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T02:00:02.756860+00:00", "source_receipt_sha256": "2e2d0a3c89a5bc48a8fb54dcb2edf1532ba963c67e995d22ba20ac17a9bf1113", "signed_final_at": "2026-12-04T02:00:11.404736+00:00", "delivered_ticket_sha256": "1de041244355d40b3c3b2c5067f0535cf402701f55cdfd75848e31943f740038", "settled_ticket_sha256": "0188255f745f3a1dc2bc5edb49140662f5fc49c8161ae716e584760abf32b473"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 4, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（アクベンス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 4], "rescues": [], "supports": ["ORDERED_PAIR_CONFIRMED"], "misses": ["WINNER_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 29.8, "profit_loss": -4210, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 29.8, "tickets": 60, "payout": 1790} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `e6551f8473eae9ad`／Learning State `49e69c131511`</sub>
