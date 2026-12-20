# 2026-12-20 SAG_08 詳細反省（自動・実購入なし）

- 公式着順：11-5-8-7-10（上位3頭 [11, 5, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 500／損益 -200／PFS 71.4%
- 参照：{"revision": "SAG_08.r2", "ticket_sha256": "95a95dffe6fb0e9545bdd385d23f5d0185e6f7d0acd91c2a6e89031b994428fa", "frozen_at": "2026-12-20T18:26:09.148548+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5710／損益 -290／PFS 95.2%
- 参照：{"final_receipt_sha256": "0e91125c385ea3c7b7c166f18f80081607c178f9e68d7857c7f0db432d9579d0", "result_receipt_sha256": "d58068744c886cd04e7f7a6326cbdb0adaa584699749a6285408ca42c6dc0a39", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8402ddce2b10d706ef4390788750719d5b1b13b98502e5abd35b5698446d4b95", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 5710, "pfs": 39.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T10:01:11.353798+00:00", "source_receipt_sha256": "9442369ece94923d778c7798c164b329d356a166ef01515cb81a58d6ad3b1fa6", "signed_final_at": "2026-12-20T10:01:26.388064+00:00", "delivered_ticket_sha256": "25ea80743c46266cf32d3a9a633bdef3154a2f62e2c849bf3b49583a0346ec23", "settled_ticket_sha256": "0e91125c385ea3c7b7c166f18f80081607c178f9e68d7857c7f0db432d9579d0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 5, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 95.2, "profit_loss": -290, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 95.2, "tickets": 60, "payout": 5710} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4ba140bb36a6b4e5`／Learning State `32ee835993c0`</sub>
