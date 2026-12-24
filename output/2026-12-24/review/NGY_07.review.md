# 2026-12-24 NGY_07 詳細反省（自動・実購入なし）

- 公式着順：5-7-8-3-4（上位3頭 [5, 7, 8]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 250／損益 -450／PFS 35.7%
- 参照：{"revision": "NGY_07.r2", "ticket_sha256": "e4e360c4ff4859741405aed28d2c0c05d64c3fdb3c157274611984f8474bb1b0", "frozen_at": "2026-12-24T16:59:20.723609+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1660／損益 -1340／PFS 55.3%
- 参照：{"final_receipt_sha256": "64a1ef87e77b4730b200222cea3a77301a0a9ada779b0f4d9b2433951a008d20", "result_receipt_sha256": "18b8a305824d20c642cb83b875bb73d3b030a97cc5b56b538dc587169fe34f08", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ef006a4f52bc88573fcd25278c51a4275eab057c6b9a43682f17c9d5bcf993bf", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 1660, "pfs": 13.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T08:00:28.629895+00:00", "source_receipt_sha256": "2bf4fac13c657a2b74a2631fbac4db10cc85e49f8c7e547c0889312ea020d24c", "signed_final_at": "2026-12-24T08:00:40.725126+00:00", "delivered_ticket_sha256": "29d461b2a052ef56f3231fb5e260272587b7ffb5d2c151995a9b1be89ded21f7", "settled_ticket_sha256": "64a1ef87e77b4730b200222cea3a77301a0a9ada779b0f4d9b2433951a008d20", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（サンロード）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 55.3, "profit_loss": -1340, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 55.3, "tickets": 30, "payout": 1660} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1353f0432a9c105f`／Learning State `8a97931f3d53`</sub>
