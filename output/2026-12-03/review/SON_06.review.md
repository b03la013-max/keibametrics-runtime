# 2026-12-03 SON_06 詳細反省（自動・実購入なし）

- 公式着順：12-4-10-9-11（上位3頭 [12, 4, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 9；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 1050／損益 -550／PFS 65.6%
- 参照：{"revision": "SON_06.r2", "ticket_sha256": "b1431e296d090e998deb273fe8df71080f3baa924a7426b40cac151870551a8b", "frozen_at": "2026-12-03T12:25:03.703386+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1050／損益 -4950／PFS 17.5%
- 参照：{"final_receipt_sha256": "fce7f2710a0d6d9ba5f841a025ff8afa8ab479ce1069fd506e33a219cca0cecd", "result_receipt_sha256": "f410a79d7f9fbedeeaf5e56e8f7f74ca7a115b2afb7b34378555f519cdec57a9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2a930d18960cd414170177991099cea72e0f418be942e1b2288d60e53b54dff3", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 3850, "pfs": 24.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T04:00:16.021692+00:00", "source_receipt_sha256": "79285ef5f9a4b189ecef3b26604d4876b2093b386d9ba84bfb9ea8dd49bd5d0b", "signed_final_at": "2026-12-03T04:00:28.973474+00:00", "delivered_ticket_sha256": "1a549531fbd5ef655ea4ff368b644293ebe8cc60eb4b9b2d0ec752da8566a030", "settled_ticket_sha256": "fce7f2710a0d6d9ba5f841a025ff8afa8ab479ce1069fd506e33a219cca0cecd"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 4, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 17.5, "profit_loss": -4950, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 17.5, "tickets": 60, "payout": 1050} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `56be342c60a78b19`／Learning State `0b19430d3a83`</sub>
