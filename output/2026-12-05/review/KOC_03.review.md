# 2026-12-05 KOC_03 詳細反省（自動・実購入なし）

- 公式着順：9-7-3-6-2（上位3頭 [9, 7, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 260／損益 -540／PFS 32.5%
- 参照：{"revision": "KOC_03.r2", "ticket_sha256": "a2a33661a4a5fdf11f964a1d0b61cd8da4e5348f65e2cd2cf909152df569649c", "frozen_at": "2026-12-05T15:20:01.335842+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2550／損益 -3450／PFS 42.5%
- 参照：{"final_receipt_sha256": "525a18791e095e71399550071de3000a4bf82677b78d0ee9d42997ab00dc6c75", "result_receipt_sha256": "1e13be9375a45e95111fd1e3b6d88cc348dc373488b1b41ce527424535d5d6ae", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "392e48d64cac1d63a8971e6f6a430cf805e18bf4d950b3aac3996366ef82c911", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 2550, "pfs": 21.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-05T06:23:12.376654+00:00", "source_receipt_sha256": "2a75470f9ad1d72c7012b41c4c11bc78b56c55bc336522048c5dc05ab7bd2a05", "signed_final_at": "2026-12-05T06:23:23.151167+00:00", "delivered_ticket_sha256": "b1a7a296915c0d9a0b2635e8d036b15a0922202349121dabaa9b1370ed855f4a", "settled_ticket_sha256": "525a18791e095e71399550071de3000a4bf82677b78d0ee9d42997ab00dc6c75"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 7, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 42.5, "profit_loss": -3450, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 42.5, "tickets": 60, "payout": 2550} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ff570b348655f12d`／Learning State `a281041ae9f2`</sub>
