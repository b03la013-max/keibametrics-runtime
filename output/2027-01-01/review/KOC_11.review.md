# 2027-01-01 KOC_11 詳細反省（自動・実購入なし）

- 公式着順：4-10-8-9-3（上位3頭 [4, 10, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 380／損益 -320／PFS 54.3%
- 参照：{"revision": "KOC_11.r2", "ticket_sha256": "7a8ce96d7fe0a2e431c41506b2dfc2c22cb28eee3221ab6c05c06136365e8a7c", "frozen_at": "2027-01-01T17:42:18.467679+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2580／損益 -3420／PFS 43.0%
- 参照：{"final_receipt_sha256": "7f739a0e0206e3ff078c77205a919e1a1343a942a119fa84019056e5ae35075c", "result_receipt_sha256": "3e354176886bc79e347a7eabd13dd5ae1102893d37425fb981dbfdefc8e8aa90", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ed56b99d6905c1831888fb27143220db34f0b2dfbb365cec927a2eb4e9b607c5", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 2580, "pfs": 24.6}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T08:43:52.008385+00:00", "source_receipt_sha256": "ab26af741143e966eadd07c9b70ab1c177833e38dc3d7c8bb4fcb9e01044ef8b", "signed_final_at": "2027-01-01T08:43:59.274658+00:00", "delivered_ticket_sha256": "605867e5479e5fbe6bfe1b7614d4fffb25d5eb9322000319a8ac95c3c92c6d3c", "settled_ticket_sha256": "7f739a0e0206e3ff078c77205a919e1a1343a942a119fa84019056e5ae35075c", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [1, 6]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 7, "HPI-L": 3}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ファストワン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 10, 8], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "OR |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 43.0, "profit_loss": -3420, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 43.0, "tickets": 60, "payout": 2580} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0f6ca766d94ed66b`／Learning State `64fbceb7ebce`</sub>
