# 2026-12-08 FNB_09 詳細反省（自動・実購入なし）

- 公式着順：10-8-3-12-1（上位3頭 [10, 8, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_09.r2", "ticket_sha256": "a175867793f3e1df1eaca65b7186bbe94354ee4f1ebb9bbf89290518d891c2eb", "frozen_at": "2026-12-08T18:06:29.801589+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 12010／損益 6010／PFS 200.2%
- 参照：{"final_receipt_sha256": "4aabdf3fa0dfee8ecc167daecaf5268a36fa75e7dcd47ed0f3c27d01898d4216", "result_receipt_sha256": "c71a0f7a22a928cf58e717c95e687bef6854e3359de3990825fff0587fc353d3", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6394ea8acc8e00934ccd29a46fbdf17f061ac7c7aba6ef8171aa8ed634f7b5a9", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 12010, "pfs": 83.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T09:10:44.759465+00:00", "source_receipt_sha256": "1b0aad019901d3fa83f7462963fcec81cf60303467a85b3e0d60635e02a47a0d", "signed_final_at": "2026-12-08T09:10:57.578781+00:00", "delivered_ticket_sha256": "b9b1666c7d65b51d126f0ab3edc7f6d4c7d32a99793e66b3794ba00dd1f3f30d", "settled_ticket_sha256": "4aabdf3fa0dfee8ecc167daecaf5268a36fa75e7dcd47ed0f3c27d01898d4216"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [7]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補6頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 8, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 200.2, "profit_loss": 6010, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `76a65ec012591441`／Learning State `d4b386857bcf`</sub>
