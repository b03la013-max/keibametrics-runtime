# 2026-12-22 NGY_09 詳細反省（自動・実購入なし）

- 公式着順：7-10-11-12-4（上位3頭 [7, 10, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 490／損益 -210／PFS 70.0%
- 参照：{"revision": "NGY_09.r2", "ticket_sha256": "ae70a2be2a3ff3023096e415f1215a80c2435ee6384af316e89729e9f626733f", "frozen_at": "2026-12-22T18:27:25.152589+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 760／損益 -5240／PFS 12.7%
- 参照：{"final_receipt_sha256": "e085bd16ef31784bafe7b6b9c6c229d015adcf9f47137ab5b7078f6652a947a8", "result_receipt_sha256": "b557ee78086647e0638d497a72595a9ff0ad4c0ce5acc1263f579b7dfb6ea43f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6f9cc41d90ef42b797ceebb542ae5a8feb06286e0517e0ba35a82c1a486caad7", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 4160, "pfs": 26.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T09:29:03.832484+00:00", "source_receipt_sha256": "9bb53ffc56fe1a7e02667bdeb234fda514ebbe1595464d7d381b6d993ad2b196", "signed_final_at": "2026-12-22T09:29:17.838989+00:00", "delivered_ticket_sha256": "5fdce9c2fb75caed497155e2bf672184bc82a837e0c8ef41c580966c354ed519", "settled_ticket_sha256": "e085bd16ef31784bafe7b6b9c6c229d015adcf9f47137ab5b7078f6652a947a8"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（パトリオットゲーム）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 10, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 12.7, "profit_loss": -5240, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 12.7, "tickets": 60, "payout": 760} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `09ac55774d7ec619`／Learning State `bb380d579bfb`</sub>
