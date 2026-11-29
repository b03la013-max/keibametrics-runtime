# 2026-11-29 KOC_08 詳細反省（自動・実購入なし）

- 公式着順：8-6-1-5-2（上位3頭 [8, 6, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 150／損益 -550／PFS 21.4%
- 参照：{"revision": "KOC_08.r2", "ticket_sha256": "46899b12a941f92284ea3543f42fef863311233e4e9ab2be05b0260955bdd52e", "frozen_at": "2026-11-29T18:06:05.885499+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 250／損益 -5750／PFS 4.2%
- 参照：{"final_receipt_sha256": "7dbe8c6318069d86b13c99056657820db3462158488cd1dcfda0e6c5ea9130d1", "result_receipt_sha256": "a515455e617571cb657940fb50cf7cff7177d6208f52af4e931f2e21101bbe70", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "545717de766f927d065c1706583158303c5543eb798643a2cb6107bcbf6a65ec", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 2170, "pfs": 20.7}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T09:40:12.308895+00:00", "source_receipt_sha256": "cb2cd5a6f9f5b38e5997732c315b8bcdf16eea23772206be8078e261c3054fff", "signed_final_at": "2026-11-29T09:40:22.695959+00:00", "delivered_ticket_sha256": "03b226210c7350ac41a2fefb33ba16bf624d7a9a4cdba70cd910025d13eb6d6b", "settled_ticket_sha256": "7dbe8c6318069d86b13c99056657820db3462158488cd1dcfda0e6c5ea9130d1"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 6, "SRI-L": 5, "T3I-L": 7, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 6, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED"], "misses": [" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 4.2, "profit_loss": -5750, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 4.2, "tickets": 60, "payout": 250} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3ef8f78ce1459da3`／Learning State `00e03b8b34b3`</sub>
