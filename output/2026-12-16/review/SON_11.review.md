# 2026-12-16 SON_11 詳細反省（自動・実購入なし）

- 公式着順：8-3-7-4-2（上位3頭 [8, 3, 7]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 430／損益 -270／PFS 61.4%
- 参照：{"revision": "SON_11.r2", "ticket_sha256": "40c8de8586669a23bd77934fd421557222137450f3990aea2ea0a2f5ccd6218d", "frozen_at": "2026-12-16T15:18:56.962484+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1840／損益 -1160／PFS 61.3%
- 参照：{"final_receipt_sha256": "74cff6bce600631afb8e70c617f88bc42f7f7c4ba1b7e7eae485a8d497fcf9a1", "result_receipt_sha256": "bf249170a30d82d0ade26f32cfb618ab7906b75b015513007c539a394faaccba", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3fc0e174bdb272834811550d67b65680f8fcc07adbcba25cd3c6a459dfa67b4d", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 38370, "pfs": 365.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T06:21:05.224270+00:00", "source_receipt_sha256": "0fe48dd509934e1367c756bf9068e1b4bf46c365c0dc552b0a51c7b6691909d9", "signed_final_at": "2026-12-16T06:21:16.995076+00:00", "delivered_ticket_sha256": "c0c26cac671dd723f4dde207353789011e0d37fac3651de1977102ffc041614d", "settled_ticket_sha256": "74cff6bce600631afb8e70c617f88bc42f7f7c4ba1b7e7eae485a8d497fcf9a1"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.004} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 3, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 61.3, "profit_loss": -1160, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 61.3, "tickets": 30, "payout": 1840} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a40f8fc054e7d7e7`／Learning State `eaf9ea105f26`</sub>
