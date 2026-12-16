# 2026-12-16 KSM_10 詳細反省（自動・実購入なし）

- 公式着順：3-2-4-5-6（上位3頭 [3, 2, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 5／2着 8／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "KSM_10.r2", "ticket_sha256": "5518e74c96e73f2415fa08831342c52a59d0487453fdcf19b696ab17714e1225", "frozen_at": "2026-12-16T14:57:20.820287+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1940／損益 -1060／PFS 64.7%
- 参照：{"final_receipt_sha256": "5e9f6f1741bb0ddb832dff82213b2fa1673d5b43c6fef7e23263ee0a9f144ab6", "result_receipt_sha256": "99315a85283fa73ffa4e2cd99a0715167a244596d26027ed5a5c47741b618834", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6997bfc349e2bf77bd6ee6a7df3d0a88e5cce3ccdf2267940db3b8477562b221", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 8650, "pfs": 82.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T05:59:29.539135+00:00", "source_receipt_sha256": "55b351551005a80ec763426eb484d916601ce613b1bd023d257ba44191293754", "signed_final_at": "2026-12-16T05:59:40.853271+00:00", "delivered_ticket_sha256": "68e1248a1fa9e53a38a2a4b415e582ededc4b960dd12dc2fef3efa76ea1a27db", "settled_ticket_sha256": "5e9f6f1741bb0ddb832dff82213b2fa1673d5b43c6fef7e23263ee0a9f144ab6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 2, "HPI-L": 7}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 64.7, "profit_loss": -1060, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 64.7, "tickets": 30, "payout": 1940} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9ba50357c24c0b6e`／Learning State `988b3db0fd44`</sub>
