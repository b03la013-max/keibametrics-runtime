# 2026-12-14 MIZ_05 詳細反省（自動・実購入なし）

- 公式着順：1-9-7-4-5（上位3頭 [1, 9, 7]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 9；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 270／損益 -430／PFS 38.6%
- 参照：{"revision": "MIZ_05.r2", "ticket_sha256": "215d0af6cee9c768ac79e8b5c34f93a07ce5ab8437816a0652ae66cfbf42a3c4", "frozen_at": "2026-12-14T12:06:06.439006+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 10；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 700／損益 -2300／PFS 23.3%
- 参照：{"final_receipt_sha256": "700a42011a2783d05396c2ff7488610fc5ed8679f346abbae21fb0cc0b88ba2b", "result_receipt_sha256": "5f698d6c1423ec96e9f560f658e6f49165f3c530a49ac1eea071c74900a5c087", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e3d9f271748e6001c0eea30739a09a0190ac710229125b0de1f46ecddb33f645", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 1900, "pfs": 13.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T03:10:23.960932+00:00", "source_receipt_sha256": "c2e941b49ed2990f8b6eedc45b62dfc7400830463d0e5323b3bcbfbc61cb640c", "signed_final_at": "2026-12-14T03:10:36.609196+00:00", "delivered_ticket_sha256": "542acecf578517ba1f9828a2e4bf70a6eefd32488b5247c920aeccab24970988", "settled_ticket_sha256": "700a42011a2783d05396c2ff7488610fc5ed8679f346abbae21fb0cc0b88ba2b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 1, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 9, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 23.3, "profit_loss": -2300, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.3, "tickets": 30, "payout": 700} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4613649d034023d4`／Learning State `ddcf1ec90841`</sub>
