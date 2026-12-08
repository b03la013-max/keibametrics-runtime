# 2026-12-08 MIZ_10 詳細反省（自動・実購入なし）

- 公式着順：10-3-6-4-5（上位3頭 [10, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 9／3着 5；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 220／損益 -480／PFS 31.4%
- 参照：{"revision": "MIZ_10.r2", "ticket_sha256": "b7fa45d545a82953275ad770879019fd9046505ff58e0357f9f8d79a621c59e1", "frozen_at": "2026-12-08T15:07:41.980428+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2810／損益 -3190／PFS 46.8%
- 参照：{"final_receipt_sha256": "7faa01021f5a36e27fb3cfdb2728b9451a0e705b8a236ebc2ea68ab89b09651b", "result_receipt_sha256": "09c22248629dfb753cf6b50208692bb9d14cb1e361ec09c8cd839fb9c68882a7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7a19b0e2699fce5aa48769faea430fc6e8642421e05c11ebe9aba5efdaba8de4", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2810, "pfs": 19.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T06:14:37.062950+00:00", "source_receipt_sha256": "c7ef2d7ea7c3995555e3f1fd49f87bbd5580b2645a238fa3ae8f4aff338f409c", "signed_final_at": "2026-12-08T06:14:46.682308+00:00", "delivered_ticket_sha256": "e0f2e92c2512a853cf3ab3c564e3c69fc1ed494327ccbf6fd6082701f4c3090f", "settled_ticket_sha256": "7faa01021f5a36e27fb3cfdb2728b9451a0e705b8a236ebc2ea68ab89b09651b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 3, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 46.8, "profit_loss": -3190, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 46.8, "tickets": 60, "payout": 2810} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2dcb3acad6f3097c`／Learning State `b181f1936ea2`</sub>
