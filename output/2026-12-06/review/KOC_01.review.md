# 2026-12-06 KOC_01 詳細反省（自動・実購入なし）

- 公式着順：5-1-2-7-9（上位3頭 [5, 1, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 6／2着 7／3着 5；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_01.r2", "ticket_sha256": "6540bf39990e40439406fc5b469f68b893d55e9d1e033f50beddb172d550a6aa", "frozen_at": "2026-12-06T14:10:18.228975+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 11／2着 1／3着 4；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 500／損益 -5500／PFS 8.3%
- 参照：{"final_receipt_sha256": "0ce2d8417003de305e05228f23518a0f3cbfe85f3de6b5c497e59c1cf546c1a2", "result_receipt_sha256": "29e898f0c0a1c638bb8ed0d7ea8f30b7854515fb0980f1bc12f52745234cbe74", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9a0d44578b3f89a5859ffb39ec631a1d9a5bae720abdfcdb84a0faedfb40efd5", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 5690, "pfs": 39.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-06T05:13:32.404593+00:00", "source_receipt_sha256": "effc03f114a40a7e3f4f859c697046063abbd36cc213a2a36e7bf71007e61d2e", "signed_final_at": "2026-12-06T05:13:44.950962+00:00", "delivered_ticket_sha256": "27947bd52e78e2c9e32b2fae22dc9dd105b495774b53fcbcb9c12442a314838e", "settled_ticket_sha256": "0ce2d8417003de305e05228f23518a0f3cbfe85f3de6b5c497e59c1cf546c1a2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 9, "TPI-L": 8, "SRI-L": 10, "T3I-L": 11, "HPI-L": 11}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ラクホマレ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 11, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 1, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 8.3, "profit_loss": -5500, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 11, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 8.3, "tickets": 60, "payout": 500} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `96d8d9d4ba0d34c5`／Learning State `ecb7caa622b8`</sub>
