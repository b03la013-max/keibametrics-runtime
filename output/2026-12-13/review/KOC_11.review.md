# 2026-12-13 KOC_11 詳細反省（自動・実購入なし）

- 公式着順：1-8-10-3-6（上位3頭 [1, 8, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1530／損益 830／PFS 218.6%
- 参照：{"revision": "KOC_11.r2", "ticket_sha256": "59c20fe458078dba15b60660779a34a1988f43a8f10f7e66de9c1e4e985b7d18", "frozen_at": "2026-12-13T19:40:55.490038+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 5960／損益 2960／PFS 198.7%
- 参照：{"final_receipt_sha256": "30763adf4958edbeefb30d63a0d00e1e98bd84652f4ca7fea74dd83d684a1a63", "result_receipt_sha256": "695903e5d1fc8d1fd13b0c11ef361487e74f0e23a96b12ddb81b9e03b9fe2122", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ec4cd75c4a558452fc69baad81243ea27a0aff39759e40b9c4918f758dd761bc", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 5960, "pfs": 38.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T10:50:07.067716+00:00", "source_receipt_sha256": "fe55e3b7a2fa39cbb7cd413b0ae0d74989e06e8d39f3b899ec4b00073b831ccc", "signed_final_at": "2026-12-13T10:50:28.196916+00:00", "delivered_ticket_sha256": "b9f72c5c869a74db1b7d3e616a161bf507c613fea8c1bf994a210e9b9c5d619d", "settled_ticket_sha256": "30763adf4958edbeefb30d63a0d00e1e98bd84652f4ca7fea74dd83d684a1a63"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 8, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 198.7, "profit_loss": 2960, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8b4fad5b6cd714c4`／Learning State `519164a062b9`</sub>
