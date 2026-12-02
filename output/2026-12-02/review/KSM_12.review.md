# 2026-12-02 KSM_12 詳細反省（自動・実購入なし）

- 公式着順：12-8-11-3-10（上位3頭 [12, 8, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 11；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "KSM_12.r2", "ticket_sha256": "1d6018b97106d7fb0375b204f95fad4f5209ce0decce88b3b3e7e84f058df04d", "frozen_at": "2026-12-02T15:30:05.599145+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 10；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 4580／損益 -1420／PFS 76.3%
- 参照：{"final_receipt_sha256": "9d89a52f0233bfb423f42fb984cc1635747a1ec4c1c5e2a6948bc22cb303f3ae", "result_receipt_sha256": "2f5a6dfd5e8f98aae0fb16d21f67ca7246de37788b159ab8da4e2d9e35d2a614", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "333030386fe140838d3a75e697b270322a1b59484c94e3240fe5b131fb137a24", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 14400, "pfs": 92.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-02T07:06:11.685986+00:00", "source_receipt_sha256": "29c4bf9976aea43e434326826e3f1e471e25b3d847bd4feb7fc888a6a22199d4", "signed_final_at": "2026-12-02T07:06:24.758338+00:00", "delivered_ticket_sha256": "088928d2f25aadbe4c765c73a421a2aab1029b9b9255740ae34890bcf6e62424", "settled_ticket_sha256": "9d89a52f0233bfb423f42fb984cc1635747a1ec4c1c5e2a6948bc22cb303f3ae"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 3, "SRI-L": 4, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スマートテンペスト）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 8, 11], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CO |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 76.3, "profit_loss": -1420, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 76.3, "tickets": 60, "payout": 4580} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `56432a0b38290dcf`／Learning State `23fc19eedfc5`</sub>
