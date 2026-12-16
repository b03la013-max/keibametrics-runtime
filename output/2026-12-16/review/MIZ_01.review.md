# 2026-12-16 MIZ_01 詳細反省（自動・実購入なし）

- 公式着順：7-10-9-6-5（上位3頭 [7, 10, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 3／3着 9；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_01.r2", "ticket_sha256": "06e29990ed1b4eed28893c9bc7a97c8aa45cf19875dce2b8dd719b450c28c4e9", "frozen_at": "2026-12-16T09:45:22.220646+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 10；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 850／損益 -2150／PFS 28.3%
- 参照：{"final_receipt_sha256": "cfdb965e6f1c176b1522e66ef413d85448eef86ed7d4f33b923f3de391864cfc", "result_receipt_sha256": "b8c52108775f39d82f98e28889012a2548966c562ac0197773174fac35007176", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "67e28db736cb37d4b8ae14632fdc00229fe23bf4d65ae0e0e0a685207ab5fcb3", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 4650, "pfs": 35.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T00:46:57.362218+00:00", "source_receipt_sha256": "209e1129fdfa137f8bb3b9461867e67a180d477e9e3846f03c0aabb3f24433e3", "signed_final_at": "2026-12-16T00:47:09.515060+00:00", "delivered_ticket_sha256": "fab7871d15fac015254bdb4d67a8e4807b217730cbdf5ba898b5b60dfe1273fd", "settled_ticket_sha256": "cfdb965e6f1c176b1522e66ef413d85448eef86ed7d4f33b923f3de391864cfc"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.138} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 10, 9], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAI |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 28.3, "profit_loss": -2150, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 28.3, "tickets": 30, "payout": 850} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c540361b961674e5`／Learning State `de5b25a63366`</sub>
