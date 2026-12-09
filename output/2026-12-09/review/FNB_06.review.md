# 2026-12-09 FNB_06 詳細反省（自動・実購入なし）

- 公式着順：3-6-1-11-5（上位3頭 [3, 6, 1]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_06.r2", "ticket_sha256": "e2247756895226846ac781313975e470b48af628036fa3a1e98f6e39914404f2", "frozen_at": "2026-12-09T16:31:20.396379+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2540／損益 -3460／PFS 42.3%
- 参照：{"final_receipt_sha256": "4e5480b91efc5b581fb258c42c45a9d3a407885f9c101e93e8fc8ab83a6e0e2e", "result_receipt_sha256": "44fa84ff18d0efb6a39a8fe02aaeeaead1d8057197084ce60de32e5fb225ec4a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0faa6fad6fede0f58266dd04e000c400561738fc531995634730b0d510336a16", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 27800, "pfs": 210.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T07:32:27.664805+00:00", "source_receipt_sha256": "691c838fa1dc0484ff0212f2b8c300886956ce1b74207babea0fe995a41710cc", "signed_final_at": "2026-12-09T07:32:39.454649+00:00", "delivered_ticket_sha256": "0cf6937b884f03a5575b2d49451d912570d747f1f0206a76c43c0b1a75832917", "settled_ticket_sha256": "4e5480b91efc5b581fb258c42c45a9d3a407885f9c101e93e8fc8ab83a6e0e2e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [7]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 6, 1], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 42.3, "profit_loss": -3460, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 42.3, "tickets": 60, "payout": 2540} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d9557924b0e25f6d`／Learning State `1abdd7fccddf`</sub>
