# 2026-11-30 KNZ_03 詳細反省（自動・実購入なし）

- 公式着順：5-7-4-8-3（上位3頭 [5, 7, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 360／損益 -340／PFS 51.4%
- 参照：{"revision": "KNZ_03.r2", "ticket_sha256": "a9359f1a7e603e76d92b8589d3af793c6c4bb36a6d1a29dd718a2a280478be3a", "frozen_at": "2026-11-30T13:10:09.530023+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2220／損益 -3780／PFS 37.0%
- 参照：{"final_receipt_sha256": "7c1c0a9ce959b910907ccbf5d8aea687b16e80ceacf537a1b1ca146226a485a0", "result_receipt_sha256": "a76e0f11370a2e206e3cf0edc741871895302bfecef8b16c5b5f2d4445a3f244", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "768478fab43e51c174761251c8ab3f5357d4391e63d7e8f1b13c7f3efacd0e96", "signed_final_ticket_count": 75, "signed_final_total_investment": 7500, "signed_final_settlement": {"invest": 7500, "refund": 0, "effective_invest": 7500, "payout": 2220, "pfs": 29.6}, "effective_revision": "REVISION_1", "source_at": "2026-11-30T04:13:11.651997+00:00", "source_receipt_sha256": "cc308344d542ec92af9ca1451d1666704c7ba0e96ba6393eb7833a035728b8a2", "signed_final_at": "2026-11-30T04:13:20.696928+00:00", "delivered_ticket_sha256": "132a4fa3c49f8e5b1eb63bb2ddee455cf0b276ac1f988293b7c0fc224d186657", "settled_ticket_sha256": "7c1c0a9ce959b910907ccbf5d8aea687b16e80ceacf537a1b1ca146226a485a0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 7, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 37.0, "profit_loss": -3780, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 37.0, "tickets": 60, "payout": 2220} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c175ca179a2c9205`／Learning State `7ddb8c01ba3b`</sub>
