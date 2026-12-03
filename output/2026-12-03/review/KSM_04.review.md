# 2026-12-03 KSM_04 詳細反省（自動・実購入なし）

- 公式着順：8-10-2-6-7（上位3頭 [8, 10, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 340／損益 -1260／PFS 21.2%
- 参照：{"revision": "KSM_04.r2", "ticket_sha256": "8d6b2051eaf910befaf0881678b14f17f6c399d644aeb0d3fffc730c3eacbc74", "frozen_at": "2026-12-03T11:15:10.408545+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 340／損益 -5660／PFS 5.7%
- 参照：{"final_receipt_sha256": "fb96cf35700236d0ff9eac8e3bc88485483e956ca52852cf4b4227b349f20737", "result_receipt_sha256": "649932294e59e05f047b3276aa9ac1f1324f81cf6bc6e4ac06d90f3353cb698f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "39f7b6ab62ae23e23c420cce71e386f88198f512276d5800ae8a7dafd1476d59", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3540, "pfs": 26.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-03T02:16:36.186076+00:00", "source_receipt_sha256": "ba44a18a257d68e08fdabe56e28332112553cf2aa61c84ffeb3542360012b994", "signed_final_at": "2026-12-03T02:16:47.442985+00:00", "delivered_ticket_sha256": "4184019437f2590ac29d390d4e2ef837a8ee8fbc20b78ae4ead2cfa67c5a4676", "settled_ticket_sha256": "fb96cf35700236d0ff9eac8e3bc88485483e956ca52852cf4b4227b349f20737"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スイートポメロ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 10, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 5.7, "profit_loss": -5660, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 5.7, "tickets": 60, "payout": 340} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `00469bfcce93bbd0`／Learning State `fe6e53decb50`</sub>
