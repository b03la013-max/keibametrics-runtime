# 2026-12-19 SAG_01 詳細反省（自動・実購入なし）

- 公式着順：9-4-8-2-3（上位3頭 [9, 4, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head, payout_positive

## PAPER

- 1着の事前順位 3／2着 4／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "SAG_01.r2", "ticket_sha256": "38417854627232853a5464316c6012ecee9b53e090e4c86615b994953ec12686", "frozen_at": "2026-12-19T14:35:19.694417+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 7／3着 1；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 4300／返還 1700／払戻 3840／損益 -460／PFS 89.3%
- 参照：{"final_receipt_sha256": "4dd189dcfb8d6623fabd966bd7b2ab27f5389d52730012702c1b80ac7f087861", "result_receipt_sha256": "a297362a7537645a2031d511cd3cbfc45cd14c0521b41c85406c1b54056a9c42", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "88ee59b389e8da1bfbed7382717cd0f0175f426ce9795e412a2e62b497e70da4", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 3600, "effective_invest": 8400, "payout": 3840, "pfs": 45.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-19T06:11:07.155478+00:00", "source_receipt_sha256": "c412d7073fd6ca4023e14de7da499cdf76aefed8dfb27f57fe042180a9034eb0", "signed_final_at": "2026-12-19T06:11:18.859174+00:00", "delivered_ticket_sha256": "6367c7669de5607120b2087709f61e126785ab70886e26b52b858f1113ef9621", "settled_ticket_sha256": "4dd189dcfb8d6623fabd966bd7b2ab27f5389d52730012702c1b80ac7f087861"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [5]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 2, "second_pre_rank": 7, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 4, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 89.3, "profit_loss": -460, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 7} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 89.3, "tickets": 60, "payout": 3840} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a50e6948d1c6ce34`／Learning State `060de8c79649`</sub>
