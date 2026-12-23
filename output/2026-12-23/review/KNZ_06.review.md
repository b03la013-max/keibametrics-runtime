# 2026-12-23 KNZ_06 詳細反省（自動・実購入なし）

- 公式着順：9-10-3-8-4（上位3頭 [9, 10, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 3／2着 5／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 500／返還 200／払戻 0／損益 -500／PFS 0.0%
- 参照：{"revision": "KNZ_06.r2", "ticket_sha256": "28001623f5cbf8f0408d8cf40d4b85a3f5ba0688d956ab3eafd178c63d4780b5", "frozen_at": "2026-12-23T14:32:09.498290+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 5／3着 2；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 1500／返還 1500／払戻 0／損益 -1500／PFS 0.0%
- 参照：{"final_receipt_sha256": "cd916691ac59e3640fab952f29f0a3790c1c9fad6e8fa240386838180331361a", "result_receipt_sha256": "301cda05aad49ca93511672c3c2a75c77ff58de0ef4aa84eb62e6889b9de6a7a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "80170e43afa5dae730c0089d91f198b2d8daba7d57f7311d2df2163c3ea318d6", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 6900, "effective_invest": 6300, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T05:35:13.277276+00:00", "source_receipt_sha256": "7cd581176a46199e579fea84331e238bf3071c8a3d355acd54aaf924f615ca41", "signed_final_at": "2026-12-23T05:35:21.923059+00:00", "delivered_ticket_sha256": "facd86c6d4ad4aec0c03283910cb9433c829b9652e48fa0b040adeccbb5e0140", "settled_ticket_sha256": "cd916691ac59e3640fab952f29f0a3790c1c9fad6e8fa240386838180331361a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [5]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 4, "HPI-L": 5}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 10, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED"], "m |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -1500, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `856e43644a3e5980`／Learning State `d594c26cba8d`</sub>
