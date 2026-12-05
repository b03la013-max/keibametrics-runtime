# 2026-12-05 SAG_01 詳細反省（自動・実購入なし）

- 公式着順：8-11-4-9-12（上位3頭 [8, 11, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 6／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1180／損益 480／PFS 168.6%
- 参照：{"revision": "SAG_01.r2", "ticket_sha256": "d97713d63539c36cbf67105bb4feb69b73d67edc7ebe85cb09cbf8468653d7b8", "frozen_at": "2026-12-05T14:00:19.134842+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 25440／損益 19440／PFS 424.0%
- 参照：{"final_receipt_sha256": "c19ad87317825bf1b7e7a4dfe13d2cf0be91b61478aec969d9ae8949984d15ca", "result_receipt_sha256": "087b867a61234d118a17b627c35ac5a4a600d9d5b3bd6b80377d75449bb41d53", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b8355ac822c607af764f38756b5ad9c0db0716affe2b3293d566688b5a4d0e19", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 25440, "pfs": 163.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-05T05:02:39.943283+00:00", "source_receipt_sha256": "90227408d6e10f16d5cfcc891082539fca9a57f120faa5c6a972c838e1207926", "signed_final_at": "2026-12-05T05:02:53.026691+00:00", "delivered_ticket_sha256": "2d055d83d43bf519771f7e8eb4b16a56c6ae1fc98dcb8f9e1e1c330c28a8b924", "settled_ticket_sha256": "c19ad87317825bf1b7e7a4dfe13d2cf0be91b61478aec969d9ae8949984d15ca"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 4, "SRI-L": 2, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 11, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 424.0, "profit_loss": 19440, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d0acd3b1b090242e`／Learning State `db8e949b5c77`</sub>
