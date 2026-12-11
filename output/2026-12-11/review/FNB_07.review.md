# 2026-12-11 FNB_07 詳細反省（自動・実購入なし）

- 公式着順：2-11-12-5-6（上位3頭 [2, 11, 12]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 870／損益 70／PFS 108.8%
- 参照：{"revision": "FNB_07.r2", "ticket_sha256": "26e8f0405b1501295fcfb5793cded00e58c6bce274a92c676ec75cd06ebe9ec0", "frozen_at": "2026-12-11T17:11:33.152362+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 290／損益 -2710／PFS 9.7%
- 参照：{"final_receipt_sha256": "3431e3452e39f0dd77cd86a993c16f7a12053a49af88ba85c3a4f1a0a3966fb3", "result_receipt_sha256": "649ebc1ea04edabcc4fa3732253974778134df69d2c46a8d33cba6a438732a16", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "82c790225857b6f5f55c27abedd23088da78874ad8427c9b12eedd64eb3bef51", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 1300, "pfs": 8.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T08:13:06.074174+00:00", "source_receipt_sha256": "5120f4694433e76454ce52f3c3467d4d6ceddf356583ac0a28641289bb72f0e1", "signed_final_at": "2026-12-11T08:13:19.190690+00:00", "delivered_ticket_sha256": "e11935084addff16fa48d22ad2bb9553ad3607872966caa6d38f62859fb66453", "settled_ticket_sha256": "3431e3452e39f0dd77cd86a993c16f7a12053a49af88ba85c3a4f1a0a3966fb3"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 11, 12], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 9.7, "profit_loss": -2710, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 9.7, "tickets": 30, "payout": 290} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f63bb555efd52dd0`／Learning State `514f7c09196c`</sub>
