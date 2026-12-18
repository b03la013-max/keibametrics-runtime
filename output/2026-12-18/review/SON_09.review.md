# 2026-12-18 SON_09 詳細反省（自動・実購入なし）

- 公式着順：4-8-6-9-1（上位3頭 [4, 8, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 4／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_09.r2", "ticket_sha256": "8ab961cb41b86db0723ea4ef9fd4fc607042f3f67b0285cee4faf696cc1646ea", "frozen_at": "2026-12-18T14:19:37.781292+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 5420／損益 -580／PFS 90.3%
- 参照：{"final_receipt_sha256": "47f7e2b885005caa09fef5c2652ffd9f714ae0bf347b00bd5f543c226e96ff1c", "result_receipt_sha256": "3d4e38ef79e31db6799d1800ee538eae99ce1016a8bfbde1f51151891474be7d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6b341bbce9bec72218d6dcedb3460da228da8ab329a4d6b40388056e9161253b", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 28160, "pfs": 234.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-18T05:22:51.438369+00:00", "source_receipt_sha256": "4bb552a4e0366fad29ac0efe579b7db181ed54aa0143b2357b2197ce4cc29980", "signed_final_at": "2026-12-18T05:23:05.629170+00:00", "delivered_ticket_sha256": "e59ecc74b90b9951c7395fcb9ab84888b553566133db80e95458a36a0b7fce41", "settled_ticket_sha256": "47f7e2b885005caa09fef5c2652ffd9f714ae0bf347b00bd5f543c226e96ff1c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 3, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.004} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 8, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 90.3, "profit_loss": -580, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 90.3, "tickets": 60, "payout": 5420} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `351f90e0b119c1de`／Learning State `8bb54c834d6d`</sub>
