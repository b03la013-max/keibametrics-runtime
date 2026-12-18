# 2026-12-18 KSM_03 詳細反省（自動・実購入なし）

- 公式着順：7-5-1-3-6（上位3頭 [7, 5, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_03.r2", "ticket_sha256": "6c03e0502d8c76c82c9a087f3c850ebaacc5ab9108ad55f4e489c84089a843a5", "frozen_at": "2026-12-18T10:46:25.814861+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 850／損益 -5150／PFS 14.2%
- 参照：{"final_receipt_sha256": "6c9dd184f7a872b786ea310ce60b8c68ecedd53ecce19fa193271a4b4c2dff2f", "result_receipt_sha256": "93d8eb560b0bc60997bfb95d784bb0db01782462148a2f4c4e4a0c3dd2e389a9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bbe7dceea61c0eee48cf0f672b2a645089bcbdbf52eaa83547b45246d991dc7c", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 3700, "pfs": 41.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T02:16:07.091324+00:00", "source_receipt_sha256": "ab32782c5752de927638f6987295fd924422b4035021853e5af8074c60f94bda", "signed_final_at": "2026-12-18T02:16:17.828712+00:00", "delivered_ticket_sha256": "15349db70ef5bc0ab3ab3a00acb9de6357ac3b2cad3b0737ede0e7ffbb629151", "settled_ticket_sha256": "6c9dd184f7a872b786ea310ce60b8c68ecedd53ecce19fa193271a4b4c2dff2f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（タイセイフリーデン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 5, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 14.2, "profit_loss": -5150, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 14.2, "tickets": 60, "payout": 850} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `29340ec455200323`／Learning State `72d289b9c948`</sub>
