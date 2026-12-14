# 2026-12-14 MIZ_11 詳細反省（自動・実購入なし）

- 公式着順：8-3-1-2-5（上位3頭 [8, 3, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 5／3着 11；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "MIZ_11.r2", "ticket_sha256": "76c070458d5aa376e832127e6a6cf473f5db6aa8a625ff24ffb15ad9bee814c1", "frozen_at": "2026-12-14T15:45:06.059501+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 12；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 2500／損益 -500／PFS 83.3%
- 参照：{"final_receipt_sha256": "30638be2fc68b863d12ab20254659bead00e2121074107a320b8c5c0f3785150", "result_receipt_sha256": "a571a2697cd643049ac6596bf4ff72ebeab3e53d98b4265493efdd8476dadded", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0a7bf99f70d2592681bc0540585e4e8a80cf40e03820aaa15ac272e9de6323f2", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 10090, "pfs": 64.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T06:54:55.479492+00:00", "source_receipt_sha256": "37bac8bea03d62b72560ab0e29d596d3527f8afa83d325c6e7c17f03e4f4ae25", "signed_final_at": "2026-12-14T06:55:08.835528+00:00", "delivered_ticket_sha256": "c667fbafaf1a58230db4547acf533dc62176c6a18867d192580d81bb94087da4", "settled_ticket_sha256": "30638be2fc68b863d12ab20254659bead00e2121074107a320b8c5c0f3785150"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（グットフォーチュン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 12, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 3, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 83.3, "profit_loss": -500, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 83.3, "tickets": 30, "payout": 2500} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `90f5e9edda2d1d87`／Learning State `cf48446c47a4`</sub>
