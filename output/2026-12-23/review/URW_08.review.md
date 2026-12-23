# 2026-12-23 URW_08 詳細反省（自動・実購入なし）

- 公式着順：5-9-4-7-6（上位3頭 [5, 9, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 10；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "URW_08.r2", "ticket_sha256": "d46a9880bf73236e478b16d6f8fcedf60b22ec96679d99b9aeee172020daec03", "frozen_at": "2026-12-23T15:18:17.747212+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 2970／損益 -30／PFS 99.0%
- 参照：{"final_receipt_sha256": "553c263f5af12fcdca71f5f30811b12a0f781ec2a6e6ede168f064c9c605ff88", "result_receipt_sha256": "af7181ec22ce5f1398ed8fc9a8ab311ff3442680dcae8c365c1b5a936d8389c5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a85cf6ca890a63b88d165c47c971f9eb03803759e3a5b5e889bfdfca325b0fa4", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 31710, "pfs": 240.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T06:20:20.826509+00:00", "source_receipt_sha256": "e3e161f8a0d6d05ae4fcecb766504c3e5f3538e05c51cac3547192615b88c15b", "signed_final_at": "2026-12-23T06:20:29.051716+00:00", "delivered_ticket_sha256": "a6f1ee07f447e6085b8dae7c7d124367862672984e3199f44e9f53d18cd46d02", "settled_ticket_sha256": "553c263f5af12fcdca71f5f30811b12a0f781ec2a6e6ede168f064c9c605ff88"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [2, 3]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.038} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 9, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 99.0, "profit_loss": -30, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 99.0, "tickets": 30, "payout": 2970} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `527e5ccdec724dfc`／Learning State `044a87ce7354`</sub>
