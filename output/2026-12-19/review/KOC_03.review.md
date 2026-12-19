# 2026-12-19 KOC_03 詳細反省（自動・実購入なし）

- 公式着順：9-10-3-6-4（上位3頭 [9, 10, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 6；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 120／損益 -680／PFS 15.0%
- 参照：{"revision": "KOC_03.r2", "ticket_sha256": "10e95320406adcbe13042308b20518159daa9b7866a83a852e989987ca6f2b98", "frozen_at": "2026-12-19T15:27:28.304009+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 280／損益 -5720／PFS 4.7%
- 参照：{"final_receipt_sha256": "f44f49125d0812159b95f94644ba630c7a22391cc047771d35dd14f7cc6f33e2", "result_receipt_sha256": "7b6ba22a19ee508e4cbe0bdd727aea45cde01ea5010dda621e4441cd932cfffc", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8f8a60e3be79a2ba72921ecf3a5b6430d05cb95a66535961edc3584fa5d8c5a4", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 7490, "pfs": 56.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-19T06:57:07.631044+00:00", "source_receipt_sha256": "e8a36e9673e42ee189cba3cf2e44578cc61257b94a2ab41695d194aca93bc48a", "signed_final_at": "2026-12-19T06:57:20.995201+00:00", "delivered_ticket_sha256": "88f9d4ad079e64176fd26a5864ac24f2f178a3914a8d48d6c4037ba062cc00cd", "settled_ticket_sha256": "f44f49125d0812159b95f94644ba630c7a22391cc047771d35dd14f7cc6f33e2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 10, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 4.7, "profit_loss": -5720, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 4.7, "tickets": 60, "payout": 280} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a73c24322c3630fa`／Learning State `94cc84bd0746`</sub>
