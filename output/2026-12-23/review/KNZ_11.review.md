# 2026-12-23 KNZ_11 詳細反省（自動・実購入なし）

- 公式着順：6-8-4-2-10（上位3頭 [6, 8, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 7／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1160／損益 460／PFS 165.7%
- 参照：{"revision": "KNZ_11.r2", "ticket_sha256": "dde0db668af8c446684de5c587556c5b1a0f2f5cc27421c63cc914989e60b28d", "frozen_at": "2026-12-23T17:37:19.482678+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 3／3着 1；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1020／損益 -1980／PFS 34.0%
- 参照：{"final_receipt_sha256": "455dab1da3f9f0b19e044469f07c5284946e3dfc8607982ee5112ec222a9e2a0", "result_receipt_sha256": "4293baa8ad52df2007cfaaa2ab000d994fb61bb70e6382de71f08325b2e197d4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a416da3800e33ff50843da00145a0d3e1805e958fa02650dde64e567fb98da1d", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T08:39:24.064715+00:00", "source_receipt_sha256": "57487834c31df191e35b01cb28c5bdfafce5ed4922863e27e0ded125884af90a", "signed_final_at": "2026-12-23T08:39:31.817081+00:00", "delivered_ticket_sha256": "4e0e52c10342dd1ded179c02e9823804b913f2429f192e6e62f49990de7ab52b", "settled_ticket_sha256": "455dab1da3f9f0b19e044469f07c5284946e3dfc8607982ee5112ec222a9e2a0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 8, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": null, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fal |
| CAPITAL | ISSUE | {"pfs": 34.0, "profit_loss": -1980, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 34.0, "tickets": 30, "payout": 1020} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ab1d139a854ff0fd`／Learning State `54a2ffdc0c50`</sub>
