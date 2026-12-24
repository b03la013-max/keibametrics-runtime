# 2026-12-24 SON_02 詳細反省（自動・実購入なし）

- 公式着順：4-5-6-3-1（上位3頭 [4, 5, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 370／損益 -330／PFS 52.9%
- 参照：{"revision": "SON_02.r2", "ticket_sha256": "613c1c9a519923c3d98cef72ca81595e971de65d833acb77348b65c858fd07fa", "frozen_at": "2026-12-24T10:37:23.302990+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1040／損益 -1960／PFS 34.7%
- 参照：{"final_receipt_sha256": "f6b65a4b36ce23c386869eadfb027c9a16b6b2d016ed0ea8867eefbc218c71d7", "result_receipt_sha256": "b88432f75337cb0c4e3d59e5707cbb00686ed4004f2068294c16c42a6fb40d5f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "37c88ba38c5faccdefb18c7066ea283737c62c2e115f17c5a9948ff1c6fdbc5a", "signed_final_ticket_count": 75, "signed_final_total_investment": 7500, "signed_final_settlement": {"invest": 7500, "refund": 0, "effective_invest": 7500, "payout": 1040, "pfs": 13.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T01:39:45.544596+00:00", "source_receipt_sha256": "6c65461a16513700964fc70d3976090e454f0d92fd20a276734af73d034f65cd", "signed_final_at": "2026-12-24T01:39:55.655457+00:00", "delivered_ticket_sha256": "43144ddfbbc60647cf97f050ab2c642d0a8f86e7b092365d1a7cf4cd29605598", "settled_ticket_sha256": "f6b65a4b36ce23c386869eadfb027c9a16b6b2d016ed0ea8867eefbc218c71d7", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [2]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ロードクローザー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 5, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 34.7, "profit_loss": -1960, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 34.7, "tickets": 30, "payout": 1040} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b15b4ed17e3d8eda`／Learning State `926ea51d9536`</sub>
