# 2026-11-29 SAG_09 詳細反省（自動・実購入なし）

- 公式着順：10-1-11-6-5（上位3頭 [10, 1, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 7／2着 4／3着 11；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_09.r2", "ticket_sha256": "cd9d44107976ffdc56e04078d42c05fafeeee0598f5600d7d23c913ab42f9d26", "frozen_at": "2026-11-29T18:55:14.387332+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 2／3着 9；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1780／損益 -4220／PFS 29.7%
- 参照：{"final_receipt_sha256": "3bf09e87728cda416f07ff234c9ab0ad4bc19d3e9800ca22face46910e2f49c4", "result_receipt_sha256": "aec807f898d73fb2b4cf6d82dea44d346e2ab7d185a766d6ca58dd4571c61ccf", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "82ffa1e9c92153e2abe3d8fc7684f748480c9d0149d80648acfa07b2f430f6f6", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T10:30:42.269485+00:00", "source_receipt_sha256": "13ab095545572520905571b6dcd0e89044ce3301d8723dc8ada44f605354edd2", "signed_final_at": "2026-11-29T10:30:56.654662+00:00", "delivered_ticket_sha256": "2aabfd0eec2aba3cd8a382d6a7524b732dfb3de1e154cda66cd310b0dee2e62d", "settled_ticket_sha256": "3bf09e87728cda416f07ff234c9ab0ad4bc19d3e9800ca22face46910e2f49c4"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 5, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ポークテソーロ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 2, "third_pre_rank": 9, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 1, 11], "rescues": [], "supports": ["P2_ROLE_CONFIRMED"], "misses":  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 29.7, "profit_loss": -4220, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 29.7, "tickets": 60, "payout": 1780} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `dbbcea318ae75c31`／Learning State `5528d9ac39c0`</sub>
