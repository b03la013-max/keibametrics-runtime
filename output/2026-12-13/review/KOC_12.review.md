# 2026-12-13 KOC_12 詳細反省（自動・実購入なし）

- 公式着順：2-12-10-5-1（上位3頭 [2, 12, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 10／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "KOC_12.r2", "ticket_sha256": "5cba772665b57a18b220892b7eb0cf72d52fe013b54009e8f8242300747e7d39", "frozen_at": "2026-12-13T20:10:06.417294+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 10；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 18310／損益 15310／PFS 610.3%
- 参照：{"final_receipt_sha256": "58acf21e6af526bc2a0eb26eb89912eb579e3d29bc9ee5c54351149b5d83fe60", "result_receipt_sha256": "55883e8588e483218af9d05065d2b13631d46648397cffc24735909956cdabce", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4a99a3d3f6105fe1e1a0c17ac95355b36262e83f523c030c813ab7e3ad89cdf0", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 36700, "pfs": 254.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T11:19:58.569047+00:00", "source_receipt_sha256": "c34a9c4cb6a26a76fff76f0c9ea7b0da14ffc72c450f96b1bc35852b30fbc95c", "signed_final_at": "2026-12-13T11:20:15.564375+00:00", "delivered_ticket_sha256": "6d6891c4b91c3ed5a194928e4bebfe76c008eb3bac2b8da840b7dcbfa561a2a6", "settled_ticket_sha256": "58acf21e6af526bc2a0eb26eb89912eb579e3d29bc9ee5c54351149b5d83fe60"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [11]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 5, "SRI-L": 6, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 12, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 610.3, "profit_loss": 15310, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0361108d65c2a6fc`／Learning State `acb08ada7586`</sub>
