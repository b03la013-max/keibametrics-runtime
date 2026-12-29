# 2026-12-29 KOC_08 詳細反省（自動・実購入なし）

- 公式着順：11-6-10-9-12（上位3頭 [11, 6, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 2830／損益 1230／PFS 176.9%
- 参照：{"revision": "KOC_08.r2", "ticket_sha256": "e71188d6c7382dd5a66c5f3f09f2c904b7fea944289a605d48b2913b9d43d9ac", "frozen_at": "2026-12-29T18:08:50.774149+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2010／損益 -3990／PFS 33.5%
- 参照：{"final_receipt_sha256": "5b3aef9f7bc4cd37fe402f025131af27a5f96b937c9001cb8b2c0136984656c6", "result_receipt_sha256": "349f3788959caf72a9b8f549b344d8ae9e2e0ce77a74f2578ad22e3d67ce7710", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "de675e52f6bad05c139faca17f78877148f77eabe89da72bf91296663d94b547", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 2010, "pfs": 12.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T09:18:25.323257+00:00", "source_receipt_sha256": "a7dc77d0db31cb90af0bc97daaa0f63edc0a1f21973bc3da4b352a516482e4d3", "signed_final_at": "2026-12-29T09:18:34.628457+00:00", "delivered_ticket_sha256": "c2b01cc3ae916405fc87a6365e3e7a470277642e81e2de7fb8cf4c823bec7850", "settled_ticket_sha256": "5b3aef9f7bc4cd37fe402f025131af27a5f96b937c9001cb8b2c0136984656c6", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 6, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 33.5, "profit_loss": -3990, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 33.5, "tickets": 60, "payout": 2010} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c47b23e36b905c44`／Learning State `3ac4efeb1c08`</sub>
