# 2026-11-30 OHI_09 詳細反省（自動・実購入なし）

- 公式着順：5-2-3-10-1（上位3頭 [5, 2, 3]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2310／損益 1610／PFS 330.0%
- 参照：{"revision": "OHI_09.r2", "ticket_sha256": "e20e07f601f617ed14dfa2443b1d5a963b9bd57e9cd7fa7613d2607570e6404c", "frozen_at": "2026-11-30T18:05:16.377790+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 1／3着 4；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1590／損益 -4410／PFS 26.5%
- 参照：{"final_receipt_sha256": "6af8c5ddc6778a1e78696d000fffe0b5c33ffd8690d2977369e109028b93dce6", "result_receipt_sha256": "151eace2c57854a4815d6a43d0f6fe77cd744693aafc8c832440a6dd1d6ed70b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f56264349072df37a84800670227c071c2c66df40811e7e87947a8f9bd3c4dd7", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T09:41:08.359270+00:00", "source_receipt_sha256": "73810182e1e0b6833cc7cac8519f0b993f3505c1dd0721f163655d6bf74e29a9", "signed_final_at": "2026-11-30T09:41:19.803717+00:00", "delivered_ticket_sha256": "0a48d0a7697fdb7db93e4a1942c42e9803fa1cdb2cea58df6e07d585ab4274da", "settled_ticket_sha256": "6af8c5ddc6778a1e78696d000fffe0b5c33ffd8690d2977369e109028b93dce6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 2, "T3I-L": 10, "HPI-L": 5}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 2, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 26.5, "profit_loss": -4410, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 26.5, "tickets": 60, "payout": 1590} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `17522b704b574b2b`／Learning State `f49ce80bcb14`</sub>
