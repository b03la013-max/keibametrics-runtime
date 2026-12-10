# 2026-12-10 NGY_08 詳細反省（自動・実購入なし）

- 公式着順：6-4-2-10-1（上位3頭 [6, 4, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 5820／損益 5120／PFS 831.4%
- 参照：{"revision": "NGY_08.r2", "ticket_sha256": "b8589d25d40ca09a685036c04d5be19972ae9b5a3d45dff681086eead5ff369d", "frozen_at": "2026-12-10T17:31:20.313893+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 260／損益 -2740／PFS 8.7%
- 参照：{"final_receipt_sha256": "08bd732d1a94b93db44230645110d6448382ce393978f8d6be876556506e630f", "result_receipt_sha256": "b19ca75cba5ccd8b8e41867bc44030ec4516bd31c4adef9bfb38ba7a87dba997", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ba9a9c995c8c8df737ec94acf525bd438fed1a66f39334a6c94f8bdf1d4f5fd6", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 8460, "pfs": 64.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T08:32:05.478616+00:00", "source_receipt_sha256": "ad38a329480b167bf71d1c6ca6209f02247756640a3a4d860bc43973cacf1747", "signed_final_at": "2026-12-10T08:32:17.476736+00:00", "delivered_ticket_sha256": "26c243a96b510f90c7c616e42624822ebe5cfdc5777119433e54ccba549ef6cb", "settled_ticket_sha256": "08bd732d1a94b93db44230645110d6448382ce393978f8d6be876556506e630f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 4, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 8.7, "profit_loss": -2740, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 8.7, "tickets": 30, "payout": 260} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `72e27cc4d6304b2a`／Learning State `866a80cdf484`</sub>
