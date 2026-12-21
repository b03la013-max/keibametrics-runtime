# 2026-12-21 SAG_07 詳細反省（自動・実購入なし）

- 公式着順：1-7-10-2-9（上位3頭 [1, 7, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 2550／損益 950／PFS 159.4%
- 参照：{"revision": "SAG_07.r2", "ticket_sha256": "9c904dc7e47ac4be8b35f9da0dce4ef00de711c30a9c0436cfd318072539962e", "frozen_at": "2026-12-21T17:29:01.758568+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1760／損益 -4240／PFS 29.3%
- 参照：{"final_receipt_sha256": "3be4558a44b59fc17a20c2b24797f2eb5c0ac2de668db9ee4d268e6eeadfea7f", "result_receipt_sha256": "c06474b5983194f1ad1290ab873624fa8de09cdfa8acf32c40da0bd2dca996a1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b870a979d751c8bf452da7bff5851ea744a3dc04604f00a67692b8886bf8ac8b", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1760, "pfs": 13.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T09:02:22.935202+00:00", "source_receipt_sha256": "1904d6a8fe62626534cc089fdf5aadf7f78b70363b540c061a01cb4a0207069e", "signed_final_at": "2026-12-21T09:02:36.293162+00:00", "delivered_ticket_sha256": "93521d20cf296a4d9a0bd9aa6d02caea9bb9b5cfc18742d12f318d829af57eaa", "settled_ticket_sha256": "3be4558a44b59fc17a20c2b24797f2eb5c0ac2de668db9ee4d268e6eeadfea7f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（イケノアサチャン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 7, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 29.3, "profit_loss": -4240, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 29.3, "tickets": 60, "payout": 1760} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bb2a31cad749acc3`／Learning State `760ba53c343d`</sub>
