# 2026-12-08 KNZ_02 詳細反省（自動・実購入なし）

- 公式着順：7-2-6-1-5（上位3頭 [7, 2, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 350／損益 -350／PFS 50.0%
- 参照：{"revision": "KNZ_02.r2", "ticket_sha256": "d4667039403addef027598f5aaa2c8bf2b74a66516a902e1efed29262a82c312", "frozen_at": "2026-12-08T14:21:02.585356+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 940／損益 -5060／PFS 15.7%
- 参照：{"final_receipt_sha256": "bc4054630a43930711c037f5ee8e94795e2de42c928c269cefe4d923ae3a17e2", "result_receipt_sha256": "5fc19799da7629dbb392ae98b3b44b63b846508ed33d395bd0d7c1529fbd8302", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "902147d41374b1274cd2b51b2a74df7d5c346f0cf1c2d2c7ea76f836a686127a", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 940, "pfs": 10.4}, "effective_revision": "REVISION_2", "source_at": "2026-12-08T05:56:05.860938+00:00", "source_receipt_sha256": "4802efaedd1c98a0e5c484e217dab385513361884c6cf11ba91432ddec6f973e", "signed_final_at": "2026-12-08T05:56:15.738587+00:00", "delivered_ticket_sha256": "1777658d24b66aa156bfa110dacd5d8e5d9d3d150c52584024f2672f730c69f2", "settled_ticket_sha256": "bc4054630a43930711c037f5ee8e94795e2de42c928c269cefe4d923ae3a17e2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.074} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 2, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 15.7, "profit_loss": -5060, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 15.7, "tickets": 60, "payout": 940} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8a1b2260e7a55a7d`／Learning State `4d85a8809b9f`</sub>
