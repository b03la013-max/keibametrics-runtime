# 2026-12-04 OHI_08 詳細反省（自動・実購入なし）

- 公式着順：2-1-8-6-5（上位3頭 [2, 1, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 800／返還 0／払戻 3470／損益 2670／PFS 433.8%
- 参照：{"revision": "OHI_08.r2", "ticket_sha256": "673b8255762927e1fff3d622d59a655c7f09a535c8dab3d1bf2c178daf5f2ad6", "frozen_at": "2026-12-04T17:35:04.741740+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 16510／損益 10510／PFS 275.2%
- 参照：{"final_receipt_sha256": "7c86f42c913297e4e950b14cda80ffc7213b971f6f27089ce883b14945654c98", "result_receipt_sha256": "9d6290fa4f0c43b690549ffd42e44807a51555153e35a7e571a17cfce549caca", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d504a32f92921b8fbe21b9d3174b87acf34a0dd61650bc6eab948e75c4b72f10", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 16510, "pfs": 125.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T09:12:05.251073+00:00", "source_receipt_sha256": "6a0af1c1212e6a75961404c53cfaf3b7ec2164f838929573f026897281cea4d8", "signed_final_at": "2026-12-04T09:12:17.126699+00:00", "delivered_ticket_sha256": "d7149a53bf5a2f9969b953bc1a7db237f859f99feafee723b496f9c90928cd57", "settled_ticket_sha256": "7c86f42c913297e4e950b14cda80ffc7213b971f6f27089ce883b14945654c98"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 1, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 275.2, "profit_loss": 10510, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `68bbfbd83ab0d530`／Learning State `27bad24f3080`</sub>
