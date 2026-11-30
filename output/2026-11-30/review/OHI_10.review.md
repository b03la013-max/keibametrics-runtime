# 2026-11-30 OHI_10 詳細反省（自動・実購入なし）

- 公式着順：8-12-14-1-4（上位3頭 [8, 12, 14]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 3130／損益 2430／PFS 447.1%
- 参照：{"revision": "OHI_10.r2", "ticket_sha256": "bccac9229fd830e8b7e6b613bc8819451cc7d9b7f0eb1b3a9575b9fa7b8f7339", "frozen_at": "2026-11-30T18:45:09.087306+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1070／損益 -4930／PFS 17.8%
- 参照：{"final_receipt_sha256": "867d39a61abd2e5aaf2305e429295ace6a92345b27fd398aaac325491ae7738d", "result_receipt_sha256": "11014881a0cb6a447062d6eeb28796ef64c2c809df4c2f9abf39bcb49eb4791f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "340a922cfe6aaf72618b157c52ebf5422446a1edac88466471d0ff61dee9ee40", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 10430, "pfs": 57.9}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T10:21:05.884757+00:00", "source_receipt_sha256": "faf0d57fd0a35b3cfb99019ddc91ebc041dddb7be42a39d993557d99e44dc40c", "signed_final_at": "2026-11-30T10:21:20.283960+00:00", "delivered_ticket_sha256": "fc0ae69c0c8bd16912063df0141d089280ecd21bd39c6a1e7da25c983baccaa0", "settled_ticket_sha256": "867d39a61abd2e5aaf2305e429295ace6a92345b27fd398aaac325491ae7738d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 12, 14], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 17.8, "profit_loss": -4930, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 17.8, "tickets": 60, "payout": 1070} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7b9af79926cb4c38`／Learning State `34c0cb7bb19f`</sub>
