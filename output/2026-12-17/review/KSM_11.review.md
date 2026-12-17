# 2026-12-17 KSM_11 詳細反省（自動・実購入なし）

- 公式着順：3-8-7-4-9（上位3頭 [3, 8, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 8；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 210／損益 -490／PFS 30.0%
- 参照：{"revision": "KSM_11.r2", "ticket_sha256": "322cb3250b49650955770d41efe44bebab539fa807b229cfe9d2966953ae0cad", "frozen_at": "2026-12-17T15:32:42.686347+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1510／損益 -1490／PFS 50.3%
- 参照：{"final_receipt_sha256": "edf36f6f0df7152f9d332ca865bc22ef2a58f04adcf45ef3fbf55206078ac1ec", "result_receipt_sha256": "82ac7d31f2609888b30f613540c76c25c5224c7c2adcc88be445172d4755858b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e5bf677ec33acd9ddf2735ec310c8339e2fba9e80aca33de2d89f2d09c1961d0", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 15980, "pfs": 133.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T07:07:08.175930+00:00", "source_receipt_sha256": "449c787257bdcb1c74b34c3ded8127b0c9ba352ddc7d46e51234ee50a8b76430", "signed_final_at": "2026-12-17T07:07:24.239101+00:00", "delivered_ticket_sha256": "dc93ad4eedb1c2bd192461cb323a0c17732d9d9651ebd6c46797fd6e401db48c", "settled_ticket_sha256": "edf36f6f0df7152f9d332ca865bc22ef2a58f04adcf45ef3fbf55206078ac1ec"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 6, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補7頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 8, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 50.3, "profit_loss": -1490, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 50.3, "tickets": 30, "payout": 1510} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `87be6bdb2965d6de`／Learning State `c36bc98a8b61`</sub>
