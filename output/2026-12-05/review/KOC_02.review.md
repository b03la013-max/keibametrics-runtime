# 2026-12-05 KOC_02 詳細反省（自動・実購入なし）

- 公式着順：3-5-2-8-7（上位3頭 [3, 5, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 6／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_02.r2", "ticket_sha256": "1931dbf4d68eba8035a1d5137808cbcfb6c30fa5c8aa6fc110d2821d84a0aada", "frozen_at": "2026-12-05T14:40:14.768474+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 44290／損益 38290／PFS 738.2%
- 参照：{"final_receipt_sha256": "40a55bd212caf1910a7d434a4625f1a4631db41012a21118d2e82b424c1aa43f", "result_receipt_sha256": "7dd6bdcd1b0989ff83a2e37ffa89be08e0e71879b6493ea3caabf5714a6e5345", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5d453300fc01a1cdb92146635dcfd082158a1b0d0a226cc8e309efc38c3d44a5", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 44290, "pfs": 335.5}, "effective_revision": "REVISION_2", "source_at": "2026-12-05T06:16:13.472578+00:00", "source_receipt_sha256": "38c68d840d670797b261184d682364e9ce79577d512bf5af4e712064687db8d4", "signed_final_at": "2026-12-05T06:16:24.858269+00:00", "delivered_ticket_sha256": "5e91919f03d7783dc5179ad68733249d756b13837c4aaa2b23c7f36efc4da4f1", "settled_ticket_sha256": "40a55bd212caf1910a7d434a4625f1a4631db41012a21118d2e82b424c1aa43f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（コスモアミュレット）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 5, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 738.2, "profit_loss": 38290, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0bc6f73f5f9d2ff0`／Learning State `806b42b895cb`</sub>
