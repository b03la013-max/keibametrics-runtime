# 2026-12-25 NGY_04 詳細反省（自動・実購入なし）

- 公式着順：2-1-7-4-6（上位3頭 [2, 1, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 960／損益 -640／PFS 60.0%
- 参照：{"revision": "NGY_04.r2", "ticket_sha256": "b7004ba037b207373708d58865e838d7ed18252b3726440e4e7de9d59a41abd5", "frozen_at": "2026-12-25T13:22:09.111359+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 680／損益 -2320／PFS 22.7%
- 参照：{"final_receipt_sha256": "bbef27c6ce78757ce59546200d5fc693acf6eee980b6eaa3b54c11ad2580ca31", "result_receipt_sha256": "ad39d7123cd4d9310ea907c9acdf71cbb22d98f14954b45356baf7041fc02c17", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1784af5bd1d963baa2d9e92cb88af160df1fcab9a741926fd931d7f8e3f1c913", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 680, "pfs": 6.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T04:26:18.439253+00:00", "source_receipt_sha256": "5e87f21d839d8a1bba0d2ed031637292a89d7d3c61f46e0a6f482cad524fa772", "signed_final_at": "2026-12-25T04:26:30.349580+00:00", "delivered_ticket_sha256": "e5912afcfd8da5d32e79160519f1725c605216f08a54265da33ece7d39f16f65", "settled_ticket_sha256": "bbef27c6ce78757ce59546200d5fc693acf6eee980b6eaa3b54c11ad2580ca31", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 1, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 22.7, "profit_loss": -2320, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 22.7, "tickets": 30, "payout": 680} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2770f4074546aa9d`／Learning State `b3fd4336efc5`</sub>
