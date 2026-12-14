# 2026-12-14 KNZ_09 詳細反省（自動・実購入なし）

- 公式着順：10-11-2-5-6（上位3頭 [10, 11, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 2／3着 8；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_09.r2", "ticket_sha256": "810c1936eb8add3533ad12422dc38c14825d076ca2e4fb2b7ca3f1aac44b0d39", "frozen_at": "2026-12-14T18:48:51.138945+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 380／損益 -2620／PFS 12.7%
- 参照：{"final_receipt_sha256": "731908c9d8de5399a59e5e6c115f954816951dd7963666574df10472e46dbb04", "result_receipt_sha256": "595637efe31c1e0a6e6865f4fb9423753710b72e9220cfdbc57ec75baacd3233", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "49d8096eeab8ec62ccb71783cdad79b2122f4c90a6ef7acc9cb5e3c252ca731e", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2030, "pfs": 14.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T09:58:07.904580+00:00", "source_receipt_sha256": "ca17416962126f486823a1e4e43ff903a9ef14c9344e2ad4d9f335afecb14ad4", "signed_final_at": "2026-12-14T09:58:17.853164+00:00", "delivered_ticket_sha256": "4f763b81857ce624265a2e14ba38e55233533e0a722686dbafe43ffb802ad788", "settled_ticket_sha256": "731908c9d8de5399a59e5e6c115f954816951dd7963666574df10472e46dbb04"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 11, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 12.7, "profit_loss": -2620, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 12.7, "tickets": 30, "payout": 380} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9966edd4c00114af`／Learning State `2d9a8813e9f2`</sub>
