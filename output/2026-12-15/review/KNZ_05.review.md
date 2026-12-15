# 2026-12-15 KNZ_05 詳細反省（自動・実購入なし）

- 公式着順：1-4-9-3-8（上位3頭 [1, 4, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 9；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 210／損益 -490／PFS 30.0%
- 参照：{"revision": "KNZ_05.r2", "ticket_sha256": "491fb7842c25a19c4b5b8e47395bda938467bbd15937b62d02bca63e7c590041", "frozen_at": "2026-12-15T16:07:08.912307+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1330／損益 -1670／PFS 44.3%
- 参照：{"final_receipt_sha256": "b2821de7f48f945546be408b4eb0df80baaac85a54ad6c210ccd6c27c6a6efb6", "result_receipt_sha256": "4ec0df272def81415ce950b92fbdebdb2df83b36b1850df6ca5ed5177b6e0f27", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4ec2dbf30e14566f6b2e7075342350eaac3aedc96e4faedd4f61ced64bbabef1", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 28530, "pfs": 237.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T07:10:22.104148+00:00", "source_receipt_sha256": "562a045662704685a410ab2251f1a3e529d295722c8dbc16e77205b976130bba", "signed_final_at": "2026-12-15T07:10:34.921501+00:00", "delivered_ticket_sha256": "c3d7b1635f927c5edd7001d365c5776ced46ea50cd168f5489515e9745cf996a", "settled_ticket_sha256": "b2821de7f48f945546be408b4eb0df80baaac85a54ad6c210ccd6c27c6a6efb6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 4, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 44.3, "profit_loss": -1670, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 44.3, "tickets": 30, "payout": 1330} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `233d015ac4022e00`／Learning State `153ebe2475c2`</sub>
