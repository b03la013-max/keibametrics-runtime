# 2026-12-22 KNZ_05 詳細反省（自動・実購入なし）

- 公式着順：2-10-7-4-8（上位3頭 [2, 10, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 600／損益 -100／PFS 85.7%
- 参照：{"revision": "KNZ_05.r2", "ticket_sha256": "ada85dd03fce253195bb051ca613f6987fc733b5d51c5be773f2d01056282248", "frozen_at": "2026-12-22T14:02:22.649903+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 9／2着 1／3着 3；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 750／損益 -5250／PFS 12.5%
- 参照：{"final_receipt_sha256": "c1851ba607abc8663515be43d27e74535046028ac1134768e115801796071b73", "result_receipt_sha256": "3b0d0b80e5f6fb7623ab744b986ffff4bef4a23be325d2f3b6f3205e0e0f256c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7c489915c7d28eee57e48e359811eb921fe343d752f069789d7b3e82f16d0fd1", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T05:04:31.574786+00:00", "source_receipt_sha256": "c3cd9e374718929bf2456267419fc993006ef0454e7cac10b3903f3369aa58a1", "signed_final_at": "2026-12-22T05:04:44.199999+00:00", "delivered_ticket_sha256": "a60b96d1de227cec856ee118ad14fbdb2d6e7db4ab796d191a700aebd0270312", "settled_ticket_sha256": "c1851ba607abc8663515be43d27e74535046028ac1134768e115801796071b73"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [5]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 9, "TPI-L": 9, "SRI-L": 9, "T3I-L": 9, "HPI-L": 8}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（グランフォワイエ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 9, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 10, 7], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 12.5, "profit_loss": -5250, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 9, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 12.5, "tickets": 60, "payout": 750} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a01a4aac0afae48c`／Learning State `fcd0311796b4`</sub>
