# 2026-11-29 KOC_02 詳細反省（自動・実購入なし）

- 公式着順：1-11-5-8-12（上位3頭 [1, 11, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 2／2着 11／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 240／損益 -460／PFS 34.3%
- 参照：{"revision": "KOC_02.r2", "ticket_sha256": "320b0ca79b07960cc56875d73abbd7bfcc6a6f252a71f449b95efc18cd46d2d8", "frozen_at": "2026-11-29T14:45:01.191156+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 11／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "1cdb28c9a10afd57bd6619335318a281cbe58c2019b58f1b6cc4182d92708e31", "result_receipt_sha256": "6f039caa25b8071b65bea30a169b962c53494dd91d87dbaf8b6fbd04fdc7b3c4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "18fe90e21299d61a7ce3568df71b53e63c4efe1c84ec41c58c8e2b30a5d554d8", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 4870, "pfs": 31.2}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T06:22:11.348116+00:00", "source_receipt_sha256": "fc7223d3d9cb9a9a13005cb5c88ffeb9f4d3a411f2a509a0fe4fa356e98a1a63", "signed_final_at": "2026-11-29T06:22:24.378394+00:00", "delivered_ticket_sha256": "d3aae129159e1964419f130fd442697475aacd34c532fa53d338fe9eb16b53f1", "settled_ticket_sha256": "1cdb28c9a10afd57bd6619335318a281cbe58c2019b58f1b6cc4182d92708e31"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 3, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（エナジールミエール）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 1, "second_pre_rank": 11, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 11, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_ |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 11} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8614689f018ec00e`／Learning State `83bd72dd695a`</sub>
