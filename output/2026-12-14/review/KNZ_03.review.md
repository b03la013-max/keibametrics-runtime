# 2026-12-14 KNZ_03 詳細反省（自動・実購入なし）

- 公式着順：7-6-2-5-4（上位3頭 [7, 6, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 710／損益 10／PFS 101.4%
- 参照：{"revision": "KNZ_03.r2", "ticket_sha256": "709e403d589affaef7ea426aa938b60f2981b145624cd04d2786557bcf3b5697", "frozen_at": "2026-12-14T15:01:22.152868+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 10260／損益 7260／PFS 342.0%
- 参照：{"final_receipt_sha256": "7277104befdc85f79a591effd128afb5b5825e052653230d8574d83e89852508", "result_receipt_sha256": "0807fdee471ef1ede276205ce85b9e4517b8a36b998bc5e92654aaee0467359c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8e75f17d720427bf4f8acddbcf6f6f54ef1b3dc3a9e74d0ee091a67383ba2577", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 10260, "pfs": 97.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T06:12:08.663647+00:00", "source_receipt_sha256": "da211a37abf40e3d583622f6ec38fd7cbe6e16fadc55f489afc0e4b55ead1ec4", "signed_final_at": "2026-12-14T06:12:19.983405+00:00", "delivered_ticket_sha256": "11c4e16e9c03c1ef4b2b1f014e8a5a3fd1bb4a2a41a63dba12a1441c637eda30", "settled_ticket_sha256": "7277104befdc85f79a591effd128afb5b5825e052653230d8574d83e89852508"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 6, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 342.0, "profit_loss": 7260, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fe1a3cdbf9320a67`／Learning State `99cfd668d332`</sub>
