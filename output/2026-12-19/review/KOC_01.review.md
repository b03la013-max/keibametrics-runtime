# 2026-12-19 KOC_01 詳細反省（自動・実購入なし）

- 公式着順：9-3-1-6-7（上位3頭 [9, 3, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 8／3着 11；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 110／損益 -690／PFS 13.8%
- 参照：{"revision": "KOC_01.r2", "ticket_sha256": "03d7f9897139af0326ca7e595e477c7bfd93e7d6a51cce3bc03487844d56cc32", "frozen_at": "2026-12-19T14:15:11.611967+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 11；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1430／損益 -4570／PFS 23.8%
- 参照：{"final_receipt_sha256": "8369fe9f46f529a9b079b65c93535bc6310f8550d9e29ddab13e6fb35ad336d2", "result_receipt_sha256": "09883e3c8832549a9b9d88309035880243039f93788164f51423e29d8b29cbdf", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "58e6072a93f283dc65ecac2ffb45ec8a7d10180527fde8257a53341199713468", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 4970, "pfs": 34.5}, "effective_revision": "REVISION_2", "source_at": "2026-12-19T05:52:07.521652+00:00", "source_receipt_sha256": "fc6fab66b3622b805d419bf53b0f19630757888faafa610ae91e64e3708afb65", "signed_final_at": "2026-12-19T05:52:21.511644+00:00", "delivered_ticket_sha256": "de0a0d773b7853ac63ea12a404d1ff973be55e7a3cdad704a6e10296be18a78c", "settled_ticket_sha256": "8369fe9f46f529a9b079b65c93535bc6310f8550d9e29ddab13e6fb35ad336d2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [2]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 8, "T3I-L": 8, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 11, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 3, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 23.8, "profit_loss": -4570, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.8, "tickets": 60, "payout": 1430} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `50feeed3905eb936`／Learning State `4d04d4ccbd52`</sub>
