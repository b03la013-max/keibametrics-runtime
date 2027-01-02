# 2027-01-02 NGY_04 詳細反省（自動・実購入なし）

- 公式着順：7-1-10-8-2（上位3頭 [7, 1, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 7／3着 5；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "NGY_04.r2", "ticket_sha256": "88c93d9ce78d66aa4ef1f15dd6f6a6608533be938ee3790a83bc863b61244076", "frozen_at": "2027-01-02T13:25:33.389791+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 5020／損益 -980／PFS 83.7%
- 参照：{"final_receipt_sha256": "04ed52d1d2c0506a5053b00a928ae8d67531772195294f4e616082f0f47e553c", "result_receipt_sha256": "2bfe7bf7d24610fb7bba27a94a44b4c3b667396bd3277cb27030a02f74ecfa81", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7964c7c6ed9f168a0fd5e7f1c928a1bba74b3197c6269bfa6f9604f26f8312b7", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 44960, "pfs": 312.2}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T04:28:02.364434+00:00", "source_receipt_sha256": "eca2a649e5c6590975930186499e74287fcfb94d5870d08982923a4ea5df3241", "signed_final_at": "2027-01-02T04:28:16.539398+00:00", "delivered_ticket_sha256": "2877c2f405d341df3e658f42097f81255664305d8f2d11d3ba8b8a6b66183736", "settled_ticket_sha256": "04ed52d1d2c0506a5053b00a928ae8d67531772195294f4e616082f0f47e553c", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 2, "T3I-L": 10, "HPI-L": 10}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（イグレックリヤン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 1, 10], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 83.7, "profit_loss": -980, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 83.7, "tickets": 60, "payout": 5020} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b699b633f54e0814`／Learning State `ac99b1033674`</sub>
