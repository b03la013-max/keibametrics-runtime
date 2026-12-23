# 2026-12-23 NGY_05 詳細反省（自動・実購入なし）

- 公式着順：11-3-8-4-5（上位3頭 [11, 3, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 4／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_05.r2", "ticket_sha256": "636ab5c31b63b31a60f1bcb2d3a474c2e6387f5959c9fe5a5ac27a3d23437436", "frozen_at": "2026-12-23T16:20:48.954114+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1720／損益 -1280／PFS 57.3%
- 参照：{"final_receipt_sha256": "61b9d43bcc663f533d0f2ed1b7bbcfdb59d10faaa17d56ddc180ddb1b4690db2", "result_receipt_sha256": "00adeb02ed915cfa57d01f143c91ce1c75cf4910b3e7a3720684b215a7440c82", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "660863e23b316d5972fd4028c3b2b8ec4c9d9f351e8bca4a1cee3e9fa4782700", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 15480, "pfs": 117.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T07:29:07.342596+00:00", "source_receipt_sha256": "e29412ce6e5fc3bf218af1b7d72cafefa37ef40529b0a8df3100ff8186145455", "signed_final_at": "2026-12-23T07:29:16.284922+00:00", "delivered_ticket_sha256": "364c8d81fe9a6f563cc9e3031186faadc3fb2d36523dbff0e263258cd3fef634", "settled_ticket_sha256": "61b9d43bcc663f533d0f2ed1b7bbcfdb59d10faaa17d56ddc180ddb1b4690db2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [6]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [11, 3, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 57.3, "profit_loss": -1280, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 57.3, "tickets": 30, "payout": 1720} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9dc83b5c8b69221b`／Learning State `e4f5972f5ea1`</sub>
