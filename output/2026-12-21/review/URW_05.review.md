# 2026-12-21 URW_05 詳細反省（自動・実購入なし）

- 公式着順：7-4-3-6-1（上位3頭 [7, 4, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 500／損益 -200／PFS 71.4%
- 参照：{"revision": "URW_05.r2", "ticket_sha256": "96f2bdf42e3333889208b9e67ea32633cc20256b30466ab1ea72802d6b98979b", "frozen_at": "2026-12-21T13:50:47.364742+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 3210／損益 -2790／PFS 53.5%
- 参照：{"final_receipt_sha256": "cd4b06c0852500f80e85037587baea2582dd9ecea230035503394b34093c37d1", "result_receipt_sha256": "dfec862aff5a0b3fd88b17fdff6116063a42ac1acf824772fd7b3bc1bb6c4789", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "87bc637354559462137128fd0e0a9f9d9a8edf4a8d5efb0e49baf724b1a71e50", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 3210, "pfs": 35.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T05:12:09.358151+00:00", "source_receipt_sha256": "78bd75f4f897c256677e0a6ad26f7052c6cec8c5ee8bb0e2e78345fa176236ac", "signed_final_at": "2026-12-21T05:12:20.283081+00:00", "delivered_ticket_sha256": "c603be5b31568624c02afed5e98556ad88a45a3b1bb120acc97b39d81ddb4258", "settled_ticket_sha256": "cd4b06c0852500f80e85037587baea2582dd9ecea230035503394b34093c37d1"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（マスターベイビー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 4, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 53.5, "profit_loss": -2790, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 53.5, "tickets": 60, "payout": 3210} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `1ea27c2fcd752402`／Learning State `f8403ef215cd`</sub>
