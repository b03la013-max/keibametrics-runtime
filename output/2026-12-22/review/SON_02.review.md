# 2026-12-22 SON_02 詳細反省（自動・実購入なし）

- 公式着順：8-3-6-7-5（上位3頭 [8, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1230／損益 -370／PFS 76.9%
- 参照：{"revision": "SON_02.r2", "ticket_sha256": "0eaae2ebda4b177887d29d93f353f522f1a1b85d234527bd2ddf2526e8e013e7", "frozen_at": "2026-12-22T10:35:07.203089+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1020／損益 -4980／PFS 17.0%
- 参照：{"final_receipt_sha256": "ae489e347cb7abc4acf8588bab359a89c3b44364449e9fac46cd3c205c2a2289", "result_receipt_sha256": "5d62e4e51d7210d0bd8d01fbd291bac9ac18f8e807430b679ef9a4ae9e14b2af", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3ab4ed350ed84eaff4a90d2857dc0eb94ee2e9276d1bef303c58776545cbda5a", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 1020, "pfs": 9.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T01:38:32.689071+00:00", "source_receipt_sha256": "88951ce49ed72e8e150bf2cb986a4fe379c36c648868e7fe19a74651106d62d0", "signed_final_at": "2026-12-22T01:38:50.756650+00:00", "delivered_ticket_sha256": "d35ce51477e3d5a3ba93ca5210e513d1016fa7a78cbbf935ef100cedcc056be1", "settled_ticket_sha256": "ae489e347cb7abc4acf8588bab359a89c3b44364449e9fac46cd3c205c2a2289"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 3, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 17.0, "profit_loss": -4980, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 17.0, "tickets": 60, "payout": 1020} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `dcb53fd40dae2a6b`／Learning State `237cc7422b96`</sub>
