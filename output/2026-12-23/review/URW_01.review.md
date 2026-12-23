# 2026-12-23 URW_01 詳細反省（自動・実購入なし）

- 公式着順：8-2-7-11-6（上位3頭 [8, 2, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 5／2着 11／3着 3；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 100／返還 600／払戻 0／損益 -100／PFS 0.0%
- 参照：{"revision": "URW_01.r2", "ticket_sha256": "0944c749f237bbc5ea5dcd831e08a924c6cf1da7c6b17ce8741d902a7eed8130", "frozen_at": "2026-12-23T11:36:55.848131+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 6／2着 8／3着 4；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 1000／返還 2000／払戻 0／損益 -1000／PFS 0.0%
- 参照：{"final_receipt_sha256": "3b4ad8f469b629f7295e0e0135adda8ae7ad4e0fbbcaa88088725a78d50c086f", "result_receipt_sha256": "08902da370f2320481565ca115fcf9ea0196f3f3c1246c49c020c06f0cc6e590", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "df48cfff5631ce60871dd0c29a42ae5dd1fd5912e52133ea0cd1de7dfe17c10d", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 7900, "effective_invest": 7700, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T02:45:50.647616+00:00", "source_receipt_sha256": "39048abb8eef4a82ff1379a1302c111b87135df9c1da767e40c1c337b487790d", "signed_final_at": "2026-12-23T02:46:01.513887+00:00", "delivered_ticket_sha256": "08a6dd1a48ce9a171957254a9199431ef4e4c5c25aa8f717f11788cf0f252820", "settled_ticket_sha256": "3b4ad8f469b629f7295e0e0135adda8ae7ad4e0fbbcaa88088725a78d50c086f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [1]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 5, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 6, "second_pre_rank": 8, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 2, 7], "rescues": ["WINNER_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFI |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -1000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 6, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8cf0fea2b31ec3f0`／Learning State `d1249920261a`</sub>
