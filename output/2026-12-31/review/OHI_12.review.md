# 2026-12-31 OHI_12 詳細反省（自動・実購入なし）

- 公式着順：14-11-1-6-9（上位3頭 [14, 11, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 810／損益 110／PFS 115.7%
- 参照：{"revision": "OHI_12.r2", "ticket_sha256": "8bb1a7d72949f065d3ecc011faf162b13b22a6e565df6533808e814281bcde2d", "frozen_at": "2026-12-31T17:15:54.857316+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1520／損益 -4480／PFS 25.3%
- 参照：{"final_receipt_sha256": "71e4d0b12293a38a230f060d8c369018b59e4f8fcee077cc425c71546c1d1d24", "result_receipt_sha256": "2fa96d4a25d56ba0922d707499dd562522f341fb21ce2ce258de6fd92911a46d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ae618d3554f04b132b51ffa7964fdfe6daae78d7093268f98431431727ec608f", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 1520, "pfs": 8.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T08:23:07.295653+00:00", "source_receipt_sha256": "09d8d4fdd8eda0d613e444bcc15ea4817a1fb9245899d36c1a3edacc0b60c7b7", "signed_final_at": "2026-12-31T08:23:18.011107+00:00", "delivered_ticket_sha256": "88d6454cba68a44b8e66cb9666504780ff15a199fba5d273f9a03449e39356e7", "settled_ticket_sha256": "71e4d0b12293a38a230f060d8c369018b59e4f8fcee077cc425c71546c1d1d24", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.106} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [14, 11, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 25.3, "profit_loss": -4480, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 25.3, "tickets": 60, "payout": 1520} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b67e63f57eb40501`／Learning State `ba555ef54cbb`</sub>
