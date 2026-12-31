# 2026-12-31 OHI_09 詳細反省（自動・実購入なし）

- 公式着順：4-7-9-6-5（上位3頭 [4, 7, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1270／損益 570／PFS 181.4%
- 参照：{"revision": "OHI_09.r2", "ticket_sha256": "a5a13c9f50ab5dbc355adfa9825984f3ea7a757cb3568f680bc0530139ba2748", "frozen_at": "2026-12-31T15:02:24.688345+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 9320／損益 3320／PFS 155.3%
- 参照：{"final_receipt_sha256": "0997fcb298e8ad97ab6d06708851d895521c818530c4e151af97d223e73e0f16", "result_receipt_sha256": "e96771b88f7d51cc97ddfa0247d929222c974ab9c748549305110c6798e6aee1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d272a9e0fd509b7e62deb52d135155985ba4b3a492c9d81b0e3b4c14d1bf6d44", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 8180, "pfs": 68.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T06:04:28.778244+00:00", "source_receipt_sha256": "c7f3c08a82df60486b5c0fa3c924e17062acfdc851424f0094f3e9cd4e3b08cc", "signed_final_at": "2026-12-31T06:04:37.245977+00:00", "delivered_ticket_sha256": "10f9d176eb0a54076b340f9c9636aa8362ee8f527a534cced404df2625eff484", "settled_ticket_sha256": "0997fcb298e8ad97ab6d06708851d895521c818530c4e151af97d223e73e0f16", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 7, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 155.3, "profit_loss": 3320, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1cbac5108260345f`／Learning State `8c401b4dcf9b`</sub>
