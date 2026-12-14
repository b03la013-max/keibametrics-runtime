# 2026-12-14 KNZ_10 詳細反省（自動・実購入なし）

- 公式着順：2-8-3-4-9（上位3頭 [2, 8, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 4／2着 8／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_10.r2", "ticket_sha256": "68448bb57f73763606038570f46a3d826d55a1f80af5880ea29f2b4a319696e1", "frozen_at": "2026-12-14T19:21:20.758185+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 9／3着 1；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "40ddd2fb76d64512ef2b935926d7071b5d6a901bda649ca1ff3d187476a98d89", "result_receipt_sha256": "481d45d47cf22f06480c31a90e380130aabdd72b33d7b293a1908269559843f2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8b03b482aeb0a97f0fe87bdf7d3d0ac1613a581306fbf0a26ac135ad287a4882", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T10:23:51.215390+00:00", "source_receipt_sha256": "cc733c4198af88766998cee576fa585fddcf7bc736c79f4367e4dbbd852d7115", "signed_final_at": "2026-12-14T10:24:04.299154+00:00", "delivered_ticket_sha256": "81e9813aec4ab30d3dfb2953145a93366a34957b15c18bef9f02ac65ca4afd15", "settled_ticket_sha256": "40ddd2fb76d64512ef2b935926d7071b5d6a901bda649ca1ff3d187476a98d89"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [1]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 5, "T3I-L": 8, "HPI-L": 4}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（オヌシナニモノ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 9, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 8, 3], "rescues": ["WINNER_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFI |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `09b50fd98a45b75d`／Learning State `7b78e11cd9fd`</sub>
