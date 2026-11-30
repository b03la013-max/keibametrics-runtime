# 2026-11-30 OHI_06 詳細反省（自動・実購入なし）

- 公式着順：3-2-5-1-8（上位3頭 [3, 2, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1410／損益 710／PFS 201.4%
- 参照：{"revision": "OHI_06.r2", "ticket_sha256": "aadae538413d8e9247a7e39d2353af7c979a77b0e1fd0488ec57eb6f3bf641ff", "frozen_at": "2026-11-30T16:17:14.378360+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 620／損益 -5380／PFS 10.3%
- 参照：{"final_receipt_sha256": "8fd6f03ceefe7198a56a63da5b033f555fefca04a1e08e1f28140364e2671bf5", "result_receipt_sha256": "a55af6685a41230b46d9cf7eae5e9fd84c31651a6e73f5d16af086908995072f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "577192cf8ee4ae3d5eec5802148a4058d0093fac3fda6f6eff29a01e15277645", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 5160, "pfs": 33.1}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T07:54:14.938467+00:00", "source_receipt_sha256": "ebdbd69293c12cc7f0566f2d902097b98ad56554c6987d1bf322387efe514546", "signed_final_at": "2026-11-30T07:54:28.018849+00:00", "delivered_ticket_sha256": "6ef503983a1b47280bf598a2763ab917f513e2474f556207c306c00f739d24b7", "settled_ticket_sha256": "8fd6f03ceefe7198a56a63da5b033f555fefca04a1e08e1f28140364e2671bf5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 10.3, "profit_loss": -5380, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 10.3, "tickets": 60, "payout": 620} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `046eaa345c074bf7`／Learning State `2771b551faaf`</sub>
