# 2026-12-07 SAG_07 詳細反省（自動・実購入なし）

- 公式着順：7-8-3-10-9（上位3頭 [7, 8, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 280／損益 -420／PFS 40.0%
- 参照：{"revision": "SAG_07.r2", "ticket_sha256": "f42a38ee0f659bd65ecda017eb31eb55f3eb5edc9f9f42c5db7d625a539c60bd", "frozen_at": "2026-12-07T17:05:44.832066+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 400／損益 -5600／PFS 6.7%
- 参照：{"final_receipt_sha256": "d1cc5290b8c3c086d2b1dfb6e69ee12ca0e30842131a32344ba7d339cd70c2b1", "result_receipt_sha256": "68cb3feab7e509302b770af91c120ab5dc15a841df64d7ccd819f76181beeab9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "35a91e9186599c9258623f81440a16db10896c2d541262673d35137bcefd1977", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 980, "pfs": 6.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T08:08:46.628295+00:00", "source_receipt_sha256": "71d16a38a181aaf05d1986bd6e0bd0aa9cf01e61b7da730e79d57580cab5df2d", "signed_final_at": "2026-12-07T08:08:58.867548+00:00", "delivered_ticket_sha256": "e1ec4147b47a8f519485d0ff7cc5f9b69c5d68e59558e4c98b16be18a26f1c5a", "settled_ticket_sha256": "d1cc5290b8c3c086d2b1dfb6e69ee12ca0e30842131a32344ba7d339cd70c2b1"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ラヴィングチャンプ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 8, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 6.7, "profit_loss": -5600, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 6.7, "tickets": 60, "payout": 400} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b23dae0c33550d18`／Learning State `7de2080b4ed0`</sub>
