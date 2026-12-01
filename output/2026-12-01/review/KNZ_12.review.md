# 2026-12-01 KNZ_12 詳細反省（自動・実購入なし）

- 公式着順：5-7-6-8-2（上位3頭 [5, 7, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 800／返還 0／払戻 340／損益 -460／PFS 42.5%
- 参照：{"revision": "KNZ_12.r2", "ticket_sha256": "7285803f34a595c10c35b0160de8668ec852bd68c55d0ae41f9168104b7ee21f", "frozen_at": "2026-12-01T19:55:11.692570+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 220／損益 -5780／PFS 3.7%
- 参照：{"final_receipt_sha256": "f2fe1370cfb8b3c1377f9b1d6d269932db7b1bae246a3e2a069d17f4cb1cd190", "result_receipt_sha256": "9ae77c2d8564a864de8aaec1f12201e9636494f3e9a68b95e2640ca27a87a91c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bfe847de25d854fb6b3ad28fe7a9b20252cf1bc064489daab5b5142138d83328", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 770, "pfs": 6.4}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T11:31:04.655926+00:00", "source_receipt_sha256": "6c4ee65a37e140396456dcb93fb67e8b1cb1a65d3962688fa1bccae17518f44b", "signed_final_at": "2026-12-01T11:31:16.823419+00:00", "delivered_ticket_sha256": "23db1814f74ac9686f4c575f679e51d77fef6d19213f5ce0d8e2a71fe4e4d1d3", "settled_ticket_sha256": "f2fe1370cfb8b3c1377f9b1d6d269932db7b1bae246a3e2a069d17f4cb1cd190"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 7, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 3.7, "profit_loss": -5780, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 3.7, "tickets": 60, "payout": 220} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8bb87f1d9efcede3`／Learning State `7bedadced00b`</sub>
