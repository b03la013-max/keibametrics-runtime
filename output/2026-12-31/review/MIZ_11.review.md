# 2026-12-31 MIZ_11 詳細反省（自動・実購入なし）

- 公式着順：4-6-9-2-7（上位3頭 [4, 6, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 600／返還 100／払戻 840／損益 240／PFS 140.0%
- 参照：{"revision": "MIZ_11.r2", "ticket_sha256": "4a036e672f0035cfe13f589c9467ff2b83b4bdd370c03d9cbd4f513af57b711a", "frozen_at": "2026-12-31T15:47:08.428867+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5840／損益 -160／PFS 97.3%
- 参照：{"final_receipt_sha256": "c5f34af0052f8fecd0b8c3af0fa80e37f8141c5dc8dd23fd0fd2774ab2cb5366", "result_receipt_sha256": "6b2081d060ab72fd6bb8c694f1825730b5bf7f0881a014de87860863c6fa63b9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fad6c9a9c2707174a5bce9960a0e3670203cf72b689589f2ad03fc96d2d91647", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 5180, "pfs": 43.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-31T07:16:29.577400+00:00", "source_receipt_sha256": "28b230655b6749f83ba8c7ed2049d74a6404dc9c8174f576f1978f53e357303d", "signed_final_at": "2026-12-31T07:16:36.755131+00:00", "delivered_ticket_sha256": "2786443380909f909e93885583762d9355d290e59a94db0fe21605ed799b0919", "settled_ticket_sha256": "c5f34af0052f8fecd0b8c3af0fa80e37f8141c5dc8dd23fd0fd2774ab2cb5366", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [8, 10]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（リトルサムシング）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 6, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 97.3, "profit_loss": -160, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 97.3, "tickets": 60, "payout": 5840} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e0ea46d6fe82a49a`／Learning State `c4e7648fa7ce`</sub>
