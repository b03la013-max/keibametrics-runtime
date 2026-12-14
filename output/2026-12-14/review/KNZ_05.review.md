# 2026-12-14 KNZ_05 詳細反省（自動・実購入なし）

- 公式着順：2-6-5-7-9（上位3頭 [2, 6, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_05.r2", "ticket_sha256": "1863894c51cd125ccfaa9c2f9cdfa0c8159c452e4bf4e83d0caa1b62104c97bb", "frozen_at": "2026-12-14T16:23:53.278788+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 2050／損益 -950／PFS 68.3%
- 参照：{"final_receipt_sha256": "ebe0bda575cdf9768ba5b9152ede17af9883afa7bd6ed2e14c11d77302ae524b", "result_receipt_sha256": "e3b1d0a843edfa713c142161abef49d7919f4722839848e69118d58ab501cd32", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "48efdd5f395c95f87663cfb8bc619d403615b16278ada7bf7eb137565461ebd0", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 11390, "pfs": 94.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T07:31:31.745879+00:00", "source_receipt_sha256": "56327ccecc06199a4b7abf89f97355536fc0204353415ee97b274c96139e26e0", "signed_final_at": "2026-12-14T07:31:43.285716+00:00", "delivered_ticket_sha256": "3af08a54375e0ec994bd988d6fad9af5e51cefc6c08897c9291e62a9e13e5f3f", "settled_ticket_sha256": "ebe0bda575cdf9768ba5b9152ede17af9883afa7bd6ed2e14c11d77302ae524b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 6, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 68.3, "profit_loss": -950, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 68.3, "tickets": 30, "payout": 2050} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `516870f061715955`／Learning State `8177d14c596e`</sub>
