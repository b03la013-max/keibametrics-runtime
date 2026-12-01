# 2026-12-01 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：6-5-7-2-11（上位3頭 [6, 5, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 3870／損益 3170／PFS 552.9%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "4b1dbdc8e48f11856782bbca1a29b5d5b88a81e5dd55b4c6438dbaca0bd9ca14", "frozen_at": "2026-12-01T16:55:12.069103+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2370／損益 -3630／PFS 39.5%
- 参照：{"final_receipt_sha256": "c08c8de281825d1746fe6257f40a3c1577be50174e3128ad306f8f52087fb151", "result_receipt_sha256": "9f72f5e896005ca9e2748c7d76375196247a1b525f1d7add206c643357840358", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8b96e290896dec4a6ff3747ef9cdcec6dec611b9c3a8c4114587070faad7d851", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 20590, "pfs": 143.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T08:32:09.903490+00:00", "source_receipt_sha256": "7e86fb11e79022ba0547cf9d4d3d4a7274bdb27388986688bce1aa2c5c682580", "signed_final_at": "2026-12-01T08:32:22.606509+00:00", "delivered_ticket_sha256": "ac88bb88140ae66e5bbe08a3e071a4cb5f756a51b165c05046c0d62edc60df97", "settled_ticket_sha256": "c08c8de281825d1746fe6257f40a3c1577be50174e3128ad306f8f52087fb151"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 39.5, "profit_loss": -3630, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 39.5, "tickets": 60, "payout": 2370} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `eee50172efcebef9`／Learning State `c58e540609c3`</sub>
