# 2026-11-29 KNZ_09 詳細反省（自動・実購入なし）

- 公式着順：8-2-4-9-5（上位3頭 [8, 2, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 9／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 650／損益 -50／PFS 92.9%
- 参照：{"revision": "KNZ_09.r2", "ticket_sha256": "8b09d651925b17f96e0927bbdd028ce315c7f215c639b5fbb675d7309b8013b6", "frozen_at": "2026-11-29T17:45:08.453621+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 800／損益 -5200／PFS 13.3%
- 参照：{"final_receipt_sha256": "a20a5881e3257e8dff319943a4d59d96d593f466c59129a9618c13e8e6d4e11d", "result_receipt_sha256": "528e100d49e8974ac269ab451d8770b7e82ebe5748b9d5115911018dd87cec6f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "32cf0d5691859cc3e65c8f24d27af336e745be994ef2273feecaa38934a58264", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 7240, "pfs": 50.3}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T09:21:06.878274+00:00", "source_receipt_sha256": "6e5aeaf68b57bcaa2c38cead324ab4c8213939593b098dc0ec054e414076124f", "signed_final_at": "2026-11-29T09:21:21.313951+00:00", "delivered_ticket_sha256": "c22f087547e9dd94587cadeca57aae3bfd8e599b9559bab4eb1b3b0257aece24", "settled_ticket_sha256": "a20a5881e3257e8dff319943a4d59d96d593f466c59129a9618c13e8e6d4e11d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 2, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 13.3, "profit_loss": -5200, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.3, "tickets": 60, "payout": 800} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d3fdee7fe07c7f88`／Learning State `e715bb974d19`</sub>
