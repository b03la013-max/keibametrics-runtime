# 2026-12-07 MIZ_12 詳細反省（自動・実購入なし）

- 公式着順：10-6-7-8-5（上位3頭 [10, 6, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 540／損益 -160／PFS 77.1%
- 参照：{"revision": "MIZ_12.r2", "ticket_sha256": "f5b08591c7a4caa582eab26e45f583b14964ef10fd2ac04cd40aae643cf2955b", "frozen_at": "2026-12-07T16:21:58.821421+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1430／損益 -4570／PFS 23.8%
- 参照：{"final_receipt_sha256": "ae8e00f486f02a1743e88dcda6aa401b4159edf6f47209ff451ff86eb2439c66", "result_receipt_sha256": "73ede4e9f5b0d4dab079d4f15f1f4c62972a45787151cbbf7f2b043aab842bba", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9b739a2d613eeaf8b8e4eedac9f1425e29eb46a558ad703491beed22b191caed", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 1430, "pfs": 11.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T07:25:00.900290+00:00", "source_receipt_sha256": "b9a820a3634d4ea8a46e6a87b3b32db9d4a762db425ad0756757a46d9f75ff65", "signed_final_at": "2026-12-07T07:25:12.250027+00:00", "delivered_ticket_sha256": "74dd835c6bf49895d4f301d05a7da4081aacdb0b1cda64fc7c519edb0b41a355", "settled_ticket_sha256": "ae8e00f486f02a1743e88dcda6aa401b4159edf6f47209ff451ff86eb2439c66"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スプラウティング）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [10, 6, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 23.8, "profit_loss": -4570, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.8, "tickets": 60, "payout": 1430} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3f59a93ccbac0cac`／Learning State `18b2cf7716bb`</sub>
