# 2026-12-15 KSM_07 詳細反省（自動・実購入なし）

- 公式着順：8-9-1-7-5（上位3頭 [8, 9, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 2／2着 3／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 540／損益 -160／PFS 77.1%
- 参照：{"revision": "KSM_07.r2", "ticket_sha256": "a14aa86351ce6013e6af91b1f4d2758bedff9f4b23777948e050c76b2e34923f", "frozen_at": "2026-12-15T13:52:08.200637+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 6／2着 1／3着 9；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "e5a3c77f524767ea74dae8b324a3a09e7a59be97960bdf0e71d01ca24c3264a5", "result_receipt_sha256": "905edf664bcbb22d01625d8bfb921149ba3d7bcca97849c75159153b423fdcbc", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "abeb39999097f3f9ac7c512098546d723d99ca792add71b2a87fd2523df2dbca", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-15T05:22:10.111245+00:00", "source_receipt_sha256": "36692dc1afc7b380d2db6b6a7c506b58d26e80ec0091957b90c3e3fdd73ed5a9", "signed_final_at": "2026-12-15T05:22:24.732954+00:00", "delivered_ticket_sha256": "b76f2a1cfdacab8ee5d5e772d702641f3ca888190515a261466254bac0d98791", "settled_ticket_sha256": "e5a3c77f524767ea74dae8b324a3a09e7a59be97960bdf0e71d01ca24c3264a5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 4, "SRI-L": 7, "T3I-L": 10, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（レイナティア）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 6, "second_pre_rank": 1, "third_pre_rank": 9, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 9, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAIR |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 6, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f3de61475c25efd9`／Learning State `3ef9e5e4094e`</sub>
