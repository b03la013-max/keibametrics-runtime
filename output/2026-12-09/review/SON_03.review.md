# 2026-12-09 SON_03 詳細反省（自動・実購入なし）

- 公式着順：1-9-8-2-7（上位3頭 [1, 9, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 330／損益 -370／PFS 47.1%
- 参照：{"revision": "SON_03.r2", "ticket_sha256": "e9f915c5f3c93c8e0e0d16c058512c469d75f6e0a3777814c8a89cfdd8dbb167", "frozen_at": "2026-12-09T10:50:13.831367+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 10190／損益 4190／PFS 169.8%
- 参照：{"final_receipt_sha256": "4d802404c73e225dc4dcf4418585f2a1ba955d7c34afac55684d737cf151d400", "result_receipt_sha256": "65a5b96df40b2a43ffc9ec8924512bb97b2c32a8603e0937758bf6dd71e757ba", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "82e9b0ca8a9f45fed59998276cc507c9f66dd81d26a03dee1603785865ddb88e", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 10190, "pfs": 84.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T01:52:45.051547+00:00", "source_receipt_sha256": "42b9438397cce2a458ee92a269ae7045ecef28baead8d42a3b275ab16ccb8e52", "signed_final_at": "2026-12-09T01:52:55.880800+00:00", "delivered_ticket_sha256": "a1ec8ef4e41b6a0ff4c4c9ee394aa0c980d6905a6195664325df925b3ed2e182", "settled_ticket_sha256": "4d802404c73e225dc4dcf4418585f2a1ba955d7c34afac55684d737cf151d400"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 9, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 169.8, "profit_loss": 4190, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2f90283b08b974e8`／Learning State `49562ef0abb8`</sub>
