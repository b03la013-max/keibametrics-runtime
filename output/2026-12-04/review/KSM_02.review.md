# 2026-12-04 KSM_02 詳細反省（自動・実購入なし）

- 公式着順：7-6-9-3-8（上位3頭 [7, 6, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1730／損益 1030／PFS 247.1%
- 参照：{"revision": "KSM_02.r2", "ticket_sha256": "e7b36166499b15cec68d9654210d682a4df910112f490cdadd5282efad5a0f50", "frozen_at": "2026-12-04T10:15:17.874386+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2140／損益 -3860／PFS 35.7%
- 参照：{"final_receipt_sha256": "364721a211bc4073f8ca5312c763d7cb23e18d435bfdbcd1a1df12f23ba3f17e", "result_receipt_sha256": "76de1083ed209ee648481b1cb9a82d341c101145c77f8d71c88d264f68c483a9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4deeefe59152aa789c606d14be9b278a786446b08fece4186b755c7d61db4b8e", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 6510, "pfs": 49.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T01:50:10.590779+00:00", "source_receipt_sha256": "e4b51fce074c99e6fb110df40ff74a94f0d5a6a1f75ad9d310e2bc438fcd15da", "signed_final_at": "2026-12-04T01:50:22.356274+00:00", "delivered_ticket_sha256": "a29d43ff9172ccd1eaefcf0751c2e4a829ed53247f03e6d87403720b23ab94d6", "settled_ticket_sha256": "364721a211bc4073f8ca5312c763d7cb23e18d435bfdbcd1a1df12f23ba3f17e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（パルストリス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 6, 9], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 35.7, "profit_loss": -3860, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 35.7, "tickets": 60, "payout": 2140} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `454db6556ba3aef6`／Learning State `91bd7596c092`</sub>
