# 2026-12-22 KNZ_02 詳細反省（自動・実購入なし）

- 公式着順：7-4-5-3-6（上位3頭 [7, 4, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 7；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 15250／損益 14450／PFS 1906.2%
- 参照：{"revision": "KNZ_02.r2", "ticket_sha256": "aba49ebd75b3a34c477e7fb66a32d86340d3ec783ae711e46f2a1b7484fa0753", "frozen_at": "2026-12-22T12:16:06.981373+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 15110／損益 9110／PFS 251.8%
- 参照：{"final_receipt_sha256": "6788f88c348d6eda8a20c3a7d87bb6e25e4d669469f0aab951c4faae5ebbf04d", "result_receipt_sha256": "d15e812eb3b79613d3f30dc6e73da5e53d84b82d98aba61688bcbe28d41e35b9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7f0e3cb6ffe63206e79a6656ef8ee316321089e02ca70bbc34932a74c3163212", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 29240, "pfs": 203.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T03:28:06.167765+00:00", "source_receipt_sha256": "e7e6d71c9f8090726bb68ae3831403bf331fbc424bfafd7b2b8331a859633016", "signed_final_at": "2026-12-22T03:28:23.072676+00:00", "delivered_ticket_sha256": "3877f69316b9d022095abbbe540643785afc1edaf1b82f797d5d352cbb79ea3b", "settled_ticket_sha256": "6788f88c348d6eda8a20c3a7d87bb6e25e4d669469f0aab951c4faae5ebbf04d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.091} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（キモンダグラス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 4, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 251.8, "profit_loss": 9110, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `003ea4dc7dd3e4f8`／Learning State `62ed1f26fc79`</sub>
