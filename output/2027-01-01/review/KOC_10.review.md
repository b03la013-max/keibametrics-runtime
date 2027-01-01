# 2027-01-01 KOC_10 詳細反省（自動・実購入なし）

- 公式着順：7-12-11-10-1（上位3頭 [7, 12, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 6／2着 8／3着 3；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_10.r2", "ticket_sha256": "5ad636e130fdb81ce25f79e81a767d242b043616a60c9dea496bccd13391d1c6", "frozen_at": "2027-01-01T17:12:16.436821+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 5650／損益 -350／PFS 94.2%
- 参照：{"final_receipt_sha256": "ebfdc23bd2925744beba27ab7c4b8036abf0003f9c432540f70e3b51d8decf0a", "result_receipt_sha256": "88b506e883d22c81615ab9d1a44eae6597a6189535b0eb49a62bbdec790d85b6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "732d8676f47914a0cbff010a3261fc537e2104900703e8181385c17e423db285", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 31330, "pfs": 217.6}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T08:13:49.527987+00:00", "source_receipt_sha256": "ff23a9b7a09c75a64e0d404b83d917e5121ec77c74dec38ca0794b892f86f18a", "signed_final_at": "2027-01-01T08:13:58.452646+00:00", "delivered_ticket_sha256": "b97408ea0b496fd162cc7ae60b8ac0b20b00d8ac6a5baaff00f5ffcc7df7b92d", "settled_ticket_sha256": "ebfdc23bd2925744beba27ab7c4b8036abf0003f9c432540f70e3b51d8decf0a", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [9]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 12, 11], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CO |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 94.2, "profit_loss": -350, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 94.2, "tickets": 60, "payout": 5650} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fc893068a148d639`／Learning State `9c728f6ae90c`</sub>
