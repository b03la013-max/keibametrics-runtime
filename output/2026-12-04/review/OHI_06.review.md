# 2026-12-04 OHI_06 詳細反省（自動・実購入なし）

- 公式着順：4-9-3-10-7（上位3頭 [4, 9, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 7；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 320／損益 -380／PFS 45.7%
- 参照：{"revision": "OHI_06.r2", "ticket_sha256": "3d5cc4acde38c44dbdd3fc11a1dddcb54fd408a0c2c787e2909036a9c71f1359", "frozen_at": "2026-12-04T16:27:03.112821+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 12；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1380／損益 -4620／PFS 23.0%
- 参照：{"final_receipt_sha256": "457c89064078f3cb5a06d96ae3723197186ccd5e33c38ed63b0c031b5168ee94", "result_receipt_sha256": "b3791480888fe540e0339c8667f095d563f19c91a41753f82498cb0690e79922", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4d0a6ca5dc8b181825ec76a7f144836fbc279160ec44f855b3310ed6cb055bf9", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 5070, "pfs": 28.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T08:04:50.141109+00:00", "source_receipt_sha256": "f1ef4a608be25595309846d2059210a611ee01df635b50d1ec6a3958e5573f5c", "signed_final_at": "2026-12-04T08:05:04.102759+00:00", "delivered_ticket_sha256": "cc0175fa8b6f03e4a42c126ed8216e35adf48b7a35a439efeea434a4851aaf0b", "settled_ticket_sha256": "457c89064078f3cb5a06d96ae3723197186ccd5e33c38ed63b0c031b5168ee94"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 8, "HPI-L": 2}, "ruled_neutral_share": 0.002} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 12, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 9, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 23.0, "profit_loss": -4620, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.0, "tickets": 60, "payout": 1380} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f836c333a2d6753f`／Learning State `ef35dc8b7a61`</sub>
