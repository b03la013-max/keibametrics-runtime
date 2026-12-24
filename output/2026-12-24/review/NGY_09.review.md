# 2026-12-24 NGY_09 詳細反省（自動・実購入なし）

- 公式着順：8-9-10-3-2（上位3頭 [8, 9, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 600／損益 -100／PFS 85.7%
- 参照：{"revision": "NGY_09.r2", "ticket_sha256": "ec0dee7eb904abd4efe1a19a939b42e0b2491de03be40487b39b8c4c93e8aba6", "frozen_at": "2026-12-24T18:12:23.033422+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1520／損益 -1480／PFS 50.7%
- 参照：{"final_receipt_sha256": "fd73e7f1c197872854b2cd99eb6b8bbf94c60c00467f3045b0d733da2d43e2d3", "result_receipt_sha256": "4d5b618721427f529098fc5861e71c71357558d251c982600f3ef80cdf530b09", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "172fdaa7dcdba6b7531c6eaf1f1e994f9284f14beee7ffeb7ae79b358aafbbdc", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 4960, "pfs": 37.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T09:14:02.692285+00:00", "source_receipt_sha256": "b5f95f6a600fa619dd24655e546b75beac071a930a3049d2bab0557951bad12f", "signed_final_at": "2026-12-24T09:14:15.766180+00:00", "delivered_ticket_sha256": "c836287bf9988e84f111a9dca7d8d3c9cba9fd86e5aee3c059091f9d4d5c9ee9", "settled_ticket_sha256": "fd73e7f1c197872854b2cd99eb6b8bbf94c60c00467f3045b0d733da2d43e2d3", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（カレンショー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 9, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 50.7, "profit_loss": -1480, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 50.7, "tickets": 30, "payout": 1520} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4d4a0dc6cf561e13`／Learning State `5c4cdcb9a20e`</sub>
