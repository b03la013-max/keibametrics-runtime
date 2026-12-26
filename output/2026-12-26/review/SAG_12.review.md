# 2026-12-26 SAG_12 詳細反省（自動・実購入なし）

- 公式着順：7-10-2-11-9（上位3頭 [7, 10, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2290／損益 1590／PFS 327.1%
- 参照：{"revision": "SAG_12.r2", "ticket_sha256": "30b80cecd89b426601dd038dfb48f498ecd2a3e1be9ffa5db698fde33a7926a2", "frozen_at": "2026-12-26T20:02:24.419332+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 11／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "a76cd25c89fe281a571f8d3363dda0f61ad57830297e922237936374729861ba", "result_receipt_sha256": "875a5c2f4f69a27be3795720f4e71275c84c2505974325cac5f05f0d17f3f027", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ad3f3ee12db5e43ea91dbc358a4ebd81485ca412ff98da0a4839f06e151b4357", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 1740, "pfs": 9.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T11:04:11.642405+00:00", "source_receipt_sha256": "5f20448164c4ddd18b7ea8eae268f31b96316a7914bf714cf8b348ac3805c894", "signed_final_at": "2026-12-26T11:04:28.797413+00:00", "delivered_ticket_sha256": "f0586150682b0f4dbec84659580267341f23784da62725470096d28c273478d5", "settled_ticket_sha256": "a76cd25c89fe281a571f8d3363dda0f61ad57830297e922237936374729861ba", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 6, "HPI-L": 7}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 2, "second_pre_rank": 11, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 10, 2], "rescues": ["P2_ROLE_RESCUE"], "supports": ["WINNER_ROLE_CONF |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 11} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3bc22f47ba33237d`／Learning State `df71d433efaa`</sub>
