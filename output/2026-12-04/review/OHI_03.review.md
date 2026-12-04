# 2026-12-04 OHI_03 詳細反省（自動・実購入なし）

- 公式着順：6-7-5-2-3（上位3頭 [6, 7, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 300／損益 -400／PFS 42.9%
- 参照：{"revision": "OHI_03.r2", "ticket_sha256": "8dac6c81b59132b050388b7cacb8cf881717c91a92c613c77f76927b7f9e0eb7", "frozen_at": "2026-12-04T14:50:12.111600+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 520／損益 -5480／PFS 8.7%
- 参照：{"final_receipt_sha256": "7c2ca6dbcec29cee11bd0c728367423951b6e08a1a0d867d8c0d643335cb442d", "result_receipt_sha256": "05479af1963d14bc022352681ee13234aa43714e4f94d0b3af976f4f6b0a9256", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "792849acb0285b87cadb63613a0b9c768a81fb4f8395846a0b598a127100b6e7", "signed_final_ticket_count": 75, "signed_final_total_investment": 7500, "signed_final_settlement": {"invest": 7500, "refund": 0, "effective_invest": 7500, "payout": 1490, "pfs": 19.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-04T05:52:38.718450+00:00", "source_receipt_sha256": "a2d59a5e789b617f960c44733ca1eda710112f8bd22096e433ca6401343ef196", "signed_final_at": "2026-12-04T05:52:48.268429+00:00", "delivered_ticket_sha256": "c1d1aac1d8a89ba7cd61567b1408f9686aafb1c9cbc699eada4164d40e48cab0", "settled_ticket_sha256": "7c2ca6dbcec29cee11bd0c728367423951b6e08a1a0d867d8c0d643335cb442d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.247} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スペシャルビート）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 7, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 8.7, "profit_loss": -5480, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 8.7, "tickets": 60, "payout": 520} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.247} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `7928fb0206735f7f`／Learning State `839cfe3b9a23`</sub>
