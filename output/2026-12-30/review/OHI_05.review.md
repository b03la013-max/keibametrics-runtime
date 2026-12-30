# 2026-12-30 OHI_05 詳細反省（自動・実購入なし）

- 公式着順：10-11-6-9-14（上位3頭 [10, 11, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 6；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 380／損益 -1220／PFS 23.8%
- 参照：{"revision": "OHI_05.r2", "ticket_sha256": "d523b8a9f5a1b04341105071d50590c87dc7b96488747f75e31285f3dd1edf4e", "frozen_at": "2026-12-30T12:47:20.531328+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1890／損益 -4110／PFS 31.5%
- 参照：{"final_receipt_sha256": "f2c5d34d9f614270052e58d7e6809aa60b84fedfd176d81a34ee90b1a5eab54e", "result_receipt_sha256": "6eca77f4a219ebea2c39e4b8dbe25c8f0848a5cda4fa789d13dcdbf31681317f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3bc29a78c65dfd1f1da143dc4163cb3259e2e69aac2b39ad254238258b7f277a", "signed_final_ticket_count": 168, "signed_final_total_investment": 16800, "signed_final_settlement": {"invest": 16800, "refund": 0, "effective_invest": 16800, "payout": 1360, "pfs": 8.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T03:53:24.378577+00:00", "source_receipt_sha256": "95ba94a91d1757fbba561b993670de37380b7746355f28e8a5b467f565d29a4e", "signed_final_at": "2026-12-30T03:53:34.430728+00:00", "delivered_ticket_sha256": "c9087f6519e472f75598693acebad425fd99d9326cf9c013418a43612c22a4a1", "settled_ticket_sha256": "f2c5d34d9f614270052e58d7e6809aa60b84fedfd176d81a34ee90b1a5eab54e", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [5]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 11, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 31.5, "profit_loss": -4110, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 31.5, "tickets": 60, "payout": 1890} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `30ce4c347f411d3f`／Learning State `ffd3efee3f9f`</sub>
