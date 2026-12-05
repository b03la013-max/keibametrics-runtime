# 2026-12-05 SAG_09 詳細反省（自動・実購入なし）

- 公式着順：9-3-6-1-5（上位3頭 [9, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 7／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 130／損益 -670／PFS 16.2%
- 参照：{"revision": "SAG_09.r2", "ticket_sha256": "b64f6bfa234e35deaa8c7ee230a60d3ccf3969c126b867cd2622f29fe42358cf", "frozen_at": "2026-12-05T18:20:10.723528+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 9220／損益 3220／PFS 153.7%
- 参照：{"final_receipt_sha256": "798737c2a79357bfb9feed91538664e467a5adf8a6b58bd68849cd29b260e56b", "result_receipt_sha256": "f66c57f8b6850652c4fff0e16a6314603c6334cd2f785768b16b4979b4c5556b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7a8a9c9bdaa9d86f2fb3682c674c1ed989045df705449dc9bb98c942f1550f0c", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 9220, "pfs": 76.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-05T09:22:42.948504+00:00", "source_receipt_sha256": "32ea28da0fe72fe5004c65fd6fbf29e3b1219aae4713067d39cec9b1ae48d271", "signed_final_at": "2026-12-05T09:22:54.509145+00:00", "delivered_ticket_sha256": "7b19d5a2aba93b8fa9da3e9f4aaebb4bcf85ea36c93fdd6968f42d5034e1029d", "settled_ticket_sha256": "798737c2a79357bfb9feed91538664e467a5adf8a6b58bd68849cd29b260e56b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 3, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 153.7, "profit_loss": 3220, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `852e54f6529eb343`／Learning State `cf217b3a2a97`</sub>
