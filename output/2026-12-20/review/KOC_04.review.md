# 2026-12-20 KOC_04 詳細反省（自動・実購入なし）

- 公式着順：11-6-5-9-3（上位3頭 [11, 6, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 140／損益 -560／PFS 20.0%
- 参照：{"revision": "KOC_04.r2", "ticket_sha256": "e636531b23b62819335053f51ccc7d4626ca5d0946d408e0abc9aa4d5053a8e4", "frozen_at": "2026-12-20T16:27:31.316109+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2050／損益 -3950／PFS 34.2%
- 参照：{"final_receipt_sha256": "4d8bdfc372a796253a389530d1b696f874ff3b241267cba8e243e062f2fa00ba", "result_receipt_sha256": "e7fcb9ec38eb5e01f47ee8154256541da5cee2df51bfad5276ee03d302ab30e4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fac331313ce21a96904a1b03f6a57af4e7bdcdd1d6d9db7f4468c8f45ab8d70f", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2050, "pfs": 14.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T07:56:08.530159+00:00", "source_receipt_sha256": "9acd507ff5016f5cc4e1f0785f4771184c7fafa531fb79e876e799f21b73d7bd", "signed_final_at": "2026-12-20T07:56:22.621974+00:00", "delivered_ticket_sha256": "f5db26fbafd3461c0d9f3235d0c5fa8c8c3e6b5d0b6580cc18e968575c3e0a01", "settled_ticket_sha256": "4d8bdfc372a796253a389530d1b696f874ff3b241267cba8e243e062f2fa00ba"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [11, 6, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 34.2, "profit_loss": -3950, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 34.2, "tickets": 60, "payout": 2050} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1fce581dad96fc9a`／Learning State `7d28b460d1db`</sub>
