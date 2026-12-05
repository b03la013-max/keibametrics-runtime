# 2026-12-05 SAG_10 詳細反省（自動・実購入なし）

- 公式着順：2-6-8-7-1（上位3頭 [2, 6, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "SAG_10.r2", "ticket_sha256": "4bd21933692f0eb9ecd2c06ff5866a152f364defc5a9d31143389c262ae47402", "frozen_at": "2026-12-05T18:51:35.995501+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 7310／損益 1310／PFS 121.8%
- 参照：{"final_receipt_sha256": "dbc49c8d08ede6f1eff4d0ef0866e255ff1e086db8e94024e5582a3fdbbf1b08", "result_receipt_sha256": "ee1ca779d8e3a7c640bcab316feff83668aacc5db9e949e298f30ad87b24b1ad", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c45d150cbdf38b4022f5ca73fb45b775bed437bbb9e689ea6dd1498bca287dd2", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 7310, "pfs": 50.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-05T09:53:03.855228+00:00", "source_receipt_sha256": "2767dc3d7ba183fd57a970114ede3ea7efc8c34bd104d5a16cfc8dc04be7578b", "signed_final_at": "2026-12-05T09:53:16.257272+00:00", "delivered_ticket_sha256": "aeb2bd736e602304451d9f8538cd441d04a97595c7a01dc5c1a6f38a1a39ad88", "settled_ticket_sha256": "dbc49c8d08ede6f1eff4d0ef0866e255ff1e086db8e94024e5582a3fdbbf1b08"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 6, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 121.8, "profit_loss": 1310, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `830fab27423bc368`／Learning State `6c2fd0d89e01`</sub>
