# 2026-12-03 OHI_01 詳細反省（自動・実購入なし）

- 公式着順：11-4-13-6-9（上位3頭 [11, 4, 13]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 8／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 900／返還 0／払戻 7320／損益 6420／PFS 813.3%
- 参照：{"revision": "OHI_01.r2", "ticket_sha256": "17f35f86b43a627281b085788ab408441d16a405d7a21c7a34e399ad64b814cd", "frozen_at": "2026-12-03T13:45:14.582808+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 10／2着 2／3着 3；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 49150／損益 43150／PFS 819.2%
- 参照：{"final_receipt_sha256": "7e7ee5ed14f03adb84692d2edbbda093bee80c90d3b07a68491ef8e1ea1180dd", "result_receipt_sha256": "05d3ac58e7acfa78405c3aca5b51044686d7b11349ce443166126828ee575d33", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "28fe5d0b66cec20fb11237c85e385ea00aac98ecb17030492edc03ba10df5802", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 6450, "pfs": 41.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T05:20:17.687835+00:00", "source_receipt_sha256": "a330976dd544d4c48b2a7611da1e5e7a4fc335a806678866e4e4e50581441121", "signed_final_at": "2026-12-03T05:20:30.363237+00:00", "delivered_ticket_sha256": "8fa02602434bcf7ea921261162ac09d38c27b6a82a1fe1992b6129c1405cd112", "settled_ticket_sha256": "7e7ee5ed14f03adb84692d2edbbda093bee80c90d3b07a68491ef8e1ea1180dd"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 7, "TPI-L": 6, "SRI-L": 10, "T3I-L": 10, "HPI-L": 11}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 10, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 4, 13], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CO |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 819.2, "profit_loss": 43150, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 10, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `76815fb1d787d13f`／Learning State `d5bb77700529`</sub>
