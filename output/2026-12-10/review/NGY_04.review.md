# 2026-12-10 NGY_04 詳細反省（自動・実購入なし）

- 公式着順：8-11-4-2-7（上位3頭 [8, 11, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 2／3着 5；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_04.r2", "ticket_sha256": "f4a3e41f44d86faa88060c312c30c612602452506119ed08a77e43aaa779dae1", "frozen_at": "2026-12-10T15:13:05.906687+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1700／損益 -1300／PFS 56.7%
- 参照：{"final_receipt_sha256": "7406d51a14011daf5e0af95fd5395874940c0beb3603f95e1af4961f06138318", "result_receipt_sha256": "9571e21cbfa20b650ee18063f25c9b82c9e92795f08c5df671cd9ecd93a07242", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "196113270c862a3b5c160a53dfdeefd4545fbb7fcebe1bb8bc83d2854b25a5e5", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 10580, "pfs": 73.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T06:13:51.859070+00:00", "source_receipt_sha256": "5d1fadfb56c8612d4010a5d9bc622439bdbd93094351e501619149d270d11d75", "signed_final_at": "2026-12-10T06:14:04.182777+00:00", "delivered_ticket_sha256": "1908c55042875695f50f3dfa416f0ed7f7fc7ba6f8ceb0f29ae439fda394a8c6", "settled_ticket_sha256": "7406d51a14011daf5e0af95fd5395874940c0beb3603f95e1af4961f06138318"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.075} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ディープシャロー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 11, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 56.7, "profit_loss": -1300, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 56.7, "tickets": 30, "payout": 1700} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f483e2d4870d03a9`／Learning State `032492c3829c`</sub>
