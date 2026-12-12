# 2026-12-12 SAG_02 詳細反省（自動・実購入なし）

- 公式着順：7-1-2-4-5（上位3頭 [7, 1, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 5／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 1600／返還 0／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"revision": "SAG_02.r2", "ticket_sha256": "084cceb9aa6e03932e751d3c8a79356a7d4da44636b653b4cb38a82a0662f494", "frozen_at": "2026-12-12T14:39:20.798139+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 3220／損益 220／PFS 107.3%
- 参照：{"final_receipt_sha256": "6c9d5f18050f5ca271fbe284cff60ad94cb27c89d69fb9df05a83b21bf29e68b", "result_receipt_sha256": "e1763544688a74f0f56312f7ffa416b635254ce9bec9db6c1679bd8364d3831f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "15fbaf9b45b551dc125c353c7ecae91532f6f39db7450e255d5b215d43f87899", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 3220, "pfs": 35.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-12T05:40:55.667928+00:00", "source_receipt_sha256": "9b304c9bc3745a14912264cb4dea7a929269954ee4dbf2e9d45fb4d4c9b21dea", "signed_final_at": "2026-12-12T05:41:06.650625+00:00", "delivered_ticket_sha256": "9f23bd3613988ad1ba8116e95c925544a620456c71b71aa895fa8949f7490a7a", "settled_ticket_sha256": "6c9d5f18050f5ca271fbe284cff60ad94cb27c89d69fb9df05a83b21bf29e68b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 2, "T3I-L": 6, "HPI-L": 5}, "ruled_neutral_share": 0.074} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 1, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 107.3, "profit_loss": 220, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d9f34e46ef295780`／Learning State `e3e7dc238187`</sub>
