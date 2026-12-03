# 2026-12-03 OHI_03 詳細反省（自動・実購入なし）

- 公式着順：5-1-3-8-7（上位3頭 [5, 1, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 5／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_03.r2", "ticket_sha256": "0baaec7aff31e8029353aadedad0e5e1a31f72f1754960654617fe6196e8f828", "frozen_at": "2026-12-03T14:50:18.285129+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 630／損益 -5370／PFS 10.5%
- 参照：{"final_receipt_sha256": "0ec297df15a74e3eb026fd6e4f980e8317e1f50e72221d57d5c73e5bb499cfd2", "result_receipt_sha256": "ac55001e529d8b9fc7ce75d699a3d879259b7ec9151fda8ff33dc39b9714e6a9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "65e9e431957153628fed9283ea4e391743b84ad4a5c534d3ad569f696c8680be", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 3490, "pfs": 33.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-03T05:52:45.675303+00:00", "source_receipt_sha256": "07ae77457f4b99ff49c0c7eefb0a983a5d7258d6e8b3ae52e9f1ce14be52d7b1", "signed_final_at": "2026-12-03T05:52:56.108945+00:00", "delivered_ticket_sha256": "e4cd91400d992953e61a464df1873856b92e7461e9f89a6380b5f5ab2affffea", "settled_ticket_sha256": "0ec297df15a74e3eb026fd6e4f980e8317e1f50e72221d57d5c73e5bb499cfd2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（シコツコブルー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 1, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 10.5, "profit_loss": -5370, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 10.5, "tickets": 60, "payout": 630} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `3d0b6bcf216f96af`／Learning State `0fe47151d7c3`</sub>
