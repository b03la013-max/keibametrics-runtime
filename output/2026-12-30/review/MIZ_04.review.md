# 2026-12-30 MIZ_04 詳細反省（自動・実購入なし）

- 公式着順：5-12-7-3-10（上位3頭 [5, 12, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1520／損益 820／PFS 217.1%
- 参照：{"revision": "MIZ_04.r2", "ticket_sha256": "0451f109f09d3df3969e77b933123af0dc3a6b8a19dcf5b4ad2450c312a6d699", "frozen_at": "2026-12-30T11:37:19.846921+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 13180／損益 7180／PFS 219.7%
- 参照：{"final_receipt_sha256": "b5da43af09c28e722e104e32c94aae7f522c0df9f00512a4661024dbeadca161", "result_receipt_sha256": "1f206dbc9156c968b0aa7977e965b2f5811e04ead5c3968d197360bd164d6567", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5b29cb6b3a7eafc103253410d3146f6e392cf6a5e583223fa67f47606182e053", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 11980, "pfs": 83.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T02:39:22.685561+00:00", "source_receipt_sha256": "24b03561b3edc0d5218b20aa04ca4eba90015168a40159ffa53a3e02aebb9543", "signed_final_at": "2026-12-30T02:39:31.299346+00:00", "delivered_ticket_sha256": "9ab45833fcd719a959479a941eb7258ed806f56c59e8892c5975efb2e1edc023", "settled_ticket_sha256": "b5da43af09c28e722e104e32c94aae7f522c0df9f00512a4661024dbeadca161", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [1]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 3, "T3I-L": 8, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 12, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 219.7, "profit_loss": 7180, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `311a260e3fdfa6d1`／Learning State `edc0f117e871`</sub>
