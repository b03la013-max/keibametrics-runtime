# 2026-12-31 KSM_02 詳細反省（自動・実購入なし）

- 公式着順：9-6-7-5-2（上位3頭 [9, 6, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 490／損益 -210／PFS 70.0%
- 参照：{"revision": "KSM_02.r2", "ticket_sha256": "f526d44f29964933880824b5f8c4f28d4a9607f9f12892a5c9ac1d92dd6ee425", "frozen_at": "2026-12-31T10:12:18.401531+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 7／3着 1；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "a8ecea191dc476622a8a4d57dcdb1ffe4f45b96253c9e4baad11411d97e47439", "result_receipt_sha256": "2929f86be2b84d92ba3b2bc6d93ce0e999befd63bef8b692fd1e13d6a1a3fac7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "11ade0967a1105c8d13f60b98e14032f1ed41a929b915fbf3995085d2286f1bc", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T01:14:20.999141+00:00", "source_receipt_sha256": "d59c3951a2d9c382e38791288d7e3d6f671daf37fe95c4e65cbbb739e9c7ab37", "signed_final_at": "2026-12-31T01:14:28.985941+00:00", "delivered_ticket_sha256": "8cea8c432e536e65e60066f1fe4a50e84c7de256511bbe1ee81ab001a4c37b97", "settled_ticket_sha256": "a8ecea191dc476622a8a4d57dcdb1ffe4f45b96253c9e4baad11411d97e47439", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.119} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（シャンドラテ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 3, "second_pre_rank": 7, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 6, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED"], |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 7} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `71c4e719bbf3481d`／Learning State `c491c06a7cfa`</sub>
