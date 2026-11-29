# 2026-11-29 KOC_05 詳細反省（自動・実購入なし）

- 公式着順：3-6-5-1-9（上位3頭 [3, 6, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 8／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 300／損益 -400／PFS 42.9%
- 参照：{"revision": "KOC_05.r2", "ticket_sha256": "50a7298d6a38781e06da8e6887fb54e474b8f12af02f1b000214455b844d5b22", "frozen_at": "2026-11-29T16:35:04.780297+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 9／2着 2／3着 4；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 280／損益 -5720／PFS 4.7%
- 参照：{"final_receipt_sha256": "0c594d84b3968ac5116cd8d890745b0e9c526ce012c9997939f75870d42aa7d2", "result_receipt_sha256": "711e4cc41947688ab51a8b6ae935fefafac16153e80003faa137ea7067bdaad9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2438ed5ce6f4d2e47a6abd39e2fb91f414a36b2028189458aa18e1dc54fb3b29", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T08:14:36.244227+00:00", "source_receipt_sha256": "d870c2460439a13360ca0793ee24cfa0b8db290392af77d74a73419848f26551", "signed_final_at": "2026-11-29T08:14:48.057377+00:00", "delivered_ticket_sha256": "c3691b1fe24b9cf182b69e9f8faf41901eb0bff96a79ab271e45e38b6c3e9245", "settled_ticket_sha256": "0c594d84b3968ac5116cd8d890745b0e9c526ce012c9997939f75870d42aa7d2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 9, "TPI-L": 9, "SRI-L": 9, "T3I-L": 10, "HPI-L": 9}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 9, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 6, 5], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED"], "mi |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 4.7, "profit_loss": -5720, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 9, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 4.7, "tickets": 60, "payout": 280} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `26bd5173af1bbe1c`／Learning State `7bb5fd515707`</sub>
