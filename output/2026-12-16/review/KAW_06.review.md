# 2026-12-16 KAW_06 詳細反省（自動・実購入なし）

- 公式着順：3-2-10-14-5（上位3頭 [3, 2, 10]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 6270／損益 5570／PFS 895.7%
- 参照：{"revision": "KAW_06.r2", "ticket_sha256": "2ae3f80caa9714ed70ea91eef8ecc96e31deb2d8afe9208aaad6963316c3de8b", "frozen_at": "2026-12-16T16:32:54.059196+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 7040／損益 4040／PFS 234.7%
- 参照：{"final_receipt_sha256": "547be9a49a97b8cd1a86881572ae851f8f6efaf2c2afca8746b4dd77942d5b3c", "result_receipt_sha256": "7d8ceab6e8a680c70f322b3e986db132a282f095cc3dc8ce01d3feafc1ce5b2f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6271df31e84a19662935a6c29495ab2e39252ccab6fc6092b3cd297af7f4ac25", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 51820, "pfs": 287.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T07:41:01.722339+00:00", "source_receipt_sha256": "3d474e556d9d63fe1b960b3813817642d65fdf9ec87355cb76d090fc3cfe27bf", "signed_final_at": "2026-12-16T07:41:15.142734+00:00", "delivered_ticket_sha256": "10f99ed852995ed0b6e12f151a386f0919f1111b6dc776785fce0c60b00f7c1b", "settled_ticket_sha256": "547be9a49a97b8cd1a86881572ae851f8f6efaf2c2afca8746b4dd77942d5b3c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（エルキーオ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 234.7, "profit_loss": 4040, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1a3dcd943e1560b5`／Learning State `acd2bca21cd1`</sub>
