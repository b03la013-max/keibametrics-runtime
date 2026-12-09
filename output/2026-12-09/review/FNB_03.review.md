# 2026-12-09 FNB_03 詳細反省（自動・実購入なし）

- 公式着順：10-11-7-8-12（上位3頭 [10, 11, 7]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 4／3着 7；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_03.r2", "ticket_sha256": "89162933709ccfbb8946639b5ec72be1091c64432350b296143e1cc6f5ad8e07", "frozen_at": "2026-12-09T14:55:05.677619+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6370／損益 370／PFS 106.2%
- 参照：{"final_receipt_sha256": "d9d6a21f834369b29dea21cdfb6dfc16b5fdbc77b9a57d459fb091aa977554b5", "result_receipt_sha256": "ccebcea0f4a3837e920d619186a93ac4e84e4b1d408e8ff61aced8b196f4b82a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ef31281ee8f15e58a7196f01e6b20646dc1ddbdc5a98d9a8e5dee8bcd968e576", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 6370, "pfs": 40.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T05:58:13.683875+00:00", "source_receipt_sha256": "1758e6453c01365110c803e9661392fbbe1709e532c9e7d6a5ef90f33cdb9537", "signed_final_at": "2026-12-09T05:58:26.468845+00:00", "delivered_ticket_sha256": "4777b601189e0576f342b2d4953d7c7d86e8c5a8fe77f7758bc47157dd5daa1a", "settled_ticket_sha256": "d9d6a21f834369b29dea21cdfb6dfc16b5fdbc77b9a57d459fb091aa977554b5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 11, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 106.2, "profit_loss": 370, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4a8c7823b583891a`／Learning State `b43644d54f78`</sub>
