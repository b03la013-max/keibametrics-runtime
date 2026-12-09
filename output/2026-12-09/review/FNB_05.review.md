# 2026-12-09 FNB_05 詳細反省（自動・実購入なし）

- 公式着順：6-8-2-5-9（上位3頭 [6, 8, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 8；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 1020／損益 320／PFS 145.7%
- 参照：{"revision": "FNB_05.r2", "ticket_sha256": "3c044a89e3c7904c2c3ebf31e9290446b6fbe2efdd33f4a7eeb7b428276f77ac", "frozen_at": "2026-12-09T16:00:36.657090+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1500／損益 -4500／PFS 25.0%
- 参照：{"final_receipt_sha256": "d20ed23a4cdb96f3171efa681376401719e091ae48ebe0bb1f4b4d0f651c5068", "result_receipt_sha256": "ddc98a956020e2b4f6ed08ca5c750671f2ae20267f37a2d556bf74d41a6a27ea", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1ad21fcc5c8bd4a6f44ebc4cbb217e6914517814aac867cec349a552b5a8232c", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 16880, "pfs": 140.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T07:02:15.940301+00:00", "source_receipt_sha256": "d9325e9031ab8758037547c5a33cd424e8848e7a65c452e7a4a882397948ecc3", "signed_final_at": "2026-12-09T07:02:27.433534+00:00", "delivered_ticket_sha256": "00c0ab3967de497e28fb6d7b2c9485ec20b0e93a55347f5d31ad9a8cb7d334ec", "settled_ticket_sha256": "d20ed23a4cdb96f3171efa681376401719e091ae48ebe0bb1f4b4d0f651c5068"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 6, "T3I-L": 8, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 8, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 25.0, "profit_loss": -4500, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 25.0, "tickets": 60, "payout": 1500} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `37660eeee6dd6a60`／Learning State `c78f215424fd`</sub>
