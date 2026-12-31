# 2026-12-31 KSM_10 詳細反省（自動・実購入なし）

- 公式着順：7-8-3-9-6（上位3頭 [7, 8, 3]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 5／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 900／返還 0／払戻 1980／損益 1080／PFS 220.0%
- 参照：{"revision": "KSM_10.r2", "ticket_sha256": "3532821c5e48f1716a104c516b7cb6d6c3c50fd4822292f60f910570b001603d", "frozen_at": "2026-12-31T14:47:19.158845+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1220／損益 -4780／PFS 20.3%
- 参照：{"final_receipt_sha256": "241ad30747b66b5ab50843a863e975a6108199f2386cfea163c2ad0e3c846ca3", "result_receipt_sha256": "aaec6addb24375dfc77fb57069a12643cb20b44f7131f879af81d2528acd84c1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4c25530947c3ce4db02468816773c6f3cb85e684c1d77001453e725a83f67b1e", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 8830, "pfs": 73.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T05:50:25.154789+00:00", "source_receipt_sha256": "2937f4843b7328d743c2b4fba45fca1ca8d75a2c0cf07f03362874a3d7fb4bbc", "signed_final_at": "2026-12-31T05:50:33.284042+00:00", "delivered_ticket_sha256": "fadc9be04124e37c99d9935097382ab7ffaf6ee892335aa540d5f4a2b1900a73", "settled_ticket_sha256": "241ad30747b66b5ab50843a863e975a6108199f2386cfea163c2ad0e3c846ca3", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 8, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 20.3, "profit_loss": -4780, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 20.3, "tickets": 60, "payout": 1220} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1d2989b3a900eab7`／Learning State `cd7c0b6a4993`</sub>
