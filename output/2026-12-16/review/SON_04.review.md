# 2026-12-16 SON_04 詳細反省（自動・実購入なし）

- 公式着順：10-8-9-1-4（上位3頭 [10, 8, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 3250／損益 2450／PFS 406.2%
- 参照：{"revision": "SON_04.r2", "ticket_sha256": "904155253d5b911531f2f9eefa3e5c0654f18e6ae57f7b7f7ed9515a78e1ee84", "frozen_at": "2026-12-16T11:34:48.586680+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1180／損益 -1820／PFS 39.3%
- 参照：{"final_receipt_sha256": "22560faf43de3418ee81bf954c1f692316aec17f1fdfd46b8b61f104282d8868", "result_receipt_sha256": "5ce14970df935f0b13b9027dce54aa32ef8386e533cbc86258ac271904ca7e21", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "641d4625b8ac32bd7b3b02c34435dcd8e200526115a1879a1280823584cd54d8", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 7160, "pfs": 54.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T02:48:08.036059+00:00", "source_receipt_sha256": "d2f945ddedab89fe728102f2cd16054d18d3551ea3ac730638126bee7d716b3b", "signed_final_at": "2026-12-16T02:48:18.100815+00:00", "delivered_ticket_sha256": "55fe80e7dade2de890b672332df998036f9f14d0b82d3cca69626ae8331b2e1b", "settled_ticket_sha256": "22560faf43de3418ee81bf954c1f692316aec17f1fdfd46b8b61f104282d8868"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 3, "SRI-L": 3, "T3I-L": 7, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 8, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 39.3, "profit_loss": -1820, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 39.3, "tickets": 30, "payout": 1180} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f0bd117f6645a366`／Learning State `ba266de1868e`</sub>
