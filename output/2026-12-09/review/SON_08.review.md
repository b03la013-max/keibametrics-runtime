# 2026-12-09 SON_08 詳細反省（自動・実購入なし）

- 公式着順：7-6-1-4-3（上位3頭 [7, 6, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 5／2着 7／3着 2；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "SON_08.r2", "ticket_sha256": "4630da444b9f63c5b0075473a18498f1630a44069eae57a81f5b9930affa57e1", "frozen_at": "2026-12-09T13:37:04.640595+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 6／2着 4／3着 2；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "e906357fc11cb914f995acd28ebd2c9fc42fcd1027efaf976f66f8f8495a8d48", "result_receipt_sha256": "cb0b0f07f0756792b561d839d3f685177f622508f645c90690acf21abb4bc4ee", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "87147f2b3d3ae8c1f8cd9bb48f3f962253724c367ee4ab87c19c021415b155b1", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T04:39:19.922202+00:00", "source_receipt_sha256": "db3ad94c412517c9624f3309c126ce722eea4f75d15ea07925f59d61a128c1ca", "signed_final_at": "2026-12-09T04:39:30.182728+00:00", "delivered_ticket_sha256": "ce6f60d04f35a06aff921d099b80ba8dce1690d5c3b6e0a9eb14dccf537e264c", "settled_ticket_sha256": "e906357fc11cb914f995acd28ebd2c9fc42fcd1027efaf976f66f8f8495a8d48"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 7, "TPI-L": 6, "SRI-L": 6, "T3I-L": 4, "HPI-L": 6}, "ruled_neutral_share": 0.004} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 6, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 6, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 6, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2cf0a293c53e72a1`／Learning State `b93c45685537`</sub>
