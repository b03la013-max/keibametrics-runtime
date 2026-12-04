# 2026-12-04 SON_01 詳細反省（自動・実購入なし）

- 公式着順：8-4-9-7-3（上位3頭 [8, 4, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 4／2着 2／3着 6；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_01.r2", "ticket_sha256": "b1a4d5f8770681efc5b16a7f18714ba8d93305b8169fd122807ef50c26428e4f", "frozen_at": "2026-12-04T09:55:10.611159+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 7／2着 9／3着 6；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "75fbfe2e8ab219ff7f9886d3dcae36bc8682cbba4f5e5bcdfc3f65e4e873351f", "result_receipt_sha256": "6d89ce9d4debb1265d965fd092bf69e5e29f1eb43628968ec49146c9d3522156", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2ce20453e81eb7b0a23e7278d3ebafaa13adb1b655a696bb3c7fce3a26f396d5", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T01:30:06.874537+00:00", "source_receipt_sha256": "c53d394c7d194d9b0dc32e993aaf6fda1da8114e53326b16f75c2fad47ef758a", "signed_final_at": "2026-12-04T01:30:20.153146+00:00", "delivered_ticket_sha256": "48bf33935a173d12e578b98898c4c411e1754b9d2dd470d17795ff31a62d865d", "settled_ticket_sha256": "75fbfe2e8ab219ff7f9886d3dcae36bc8682cbba4f5e5bcdfc3f65e4e873351f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 8, "TPI-L": 6, "SRI-L": 8, "T3I-L": 10, "HPI-L": 6}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 7, "second_pre_rank": 9, "third_pre_rank": 6, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 4, 9], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": ["WINNER_ROLE_ |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 7, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bc0f0b82d60959a3`／Learning State `46e4b78d162f`</sub>
