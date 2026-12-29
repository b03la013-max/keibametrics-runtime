# 2026-12-29 MIZ_05 詳細反省（自動・実購入なし）

- 公式着順：2-10-4-5-12（上位3頭 [2, 10, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 6／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 200／損益 -500／PFS 28.6%
- 参照：{"revision": "MIZ_05.r2", "ticket_sha256": "e93ecae6e28d37a158a5448a1c17aadd4e4479719664663d4016fb12dd671bc4", "frozen_at": "2026-12-29T12:27:10.703900+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5250／損益 -750／PFS 87.5%
- 参照：{"final_receipt_sha256": "9fcfabf6eb2b87022c5461c1e9ebe9393db674ee58e42a90bbbf5c80ccea7a16", "result_receipt_sha256": "98e79df07274a4cf893f2e6e98170079638afce7f3783855a57bef51ee53af40", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3c934a0dae570a6739f27395da8747fd8bddab387b04a3db1092e9bb879f88a1", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 5250, "pfs": 33.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T03:33:13.426420+00:00", "source_receipt_sha256": "33f90fe0c5665e511ad13c87a5b05fc672ab7f698ad23d6b884c4bbff8c6a5b2", "signed_final_at": "2026-12-29T03:33:24.960414+00:00", "delivered_ticket_sha256": "dbe7abe6916b7ac2852ddf3f8f51840e65401c2ec34f2e40ae347642a8c038d3", "settled_ticket_sha256": "9fcfabf6eb2b87022c5461c1e9ebe9393db674ee58e42a90bbbf5c80ccea7a16", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 1, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 10, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 87.5, "profit_loss": -750, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 87.5, "tickets": 60, "payout": 5250} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2dc6470ca3e76f19`／Learning State `929779f92315`</sub>
