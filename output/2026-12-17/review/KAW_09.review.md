# 2026-12-17 KAW_09 詳細反省（自動・実購入なし）

- 公式着順：6-4-7-5-3（上位3頭 [6, 4, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 790／損益 -810／PFS 49.4%
- 参照：{"revision": "KAW_09.r2", "ticket_sha256": "cd6595fe817e1e46a02bf0770c1294462957293864b6d9d142e90eacc86c99ab", "frozen_at": "2026-12-17T18:16:31.673319+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1700／損益 -1300／PFS 56.7%
- 参照：{"final_receipt_sha256": "95675045c3a647fa48d663a850594bf12f24708ab7be9297276ac7a6cb4dd966", "result_receipt_sha256": "0f7b90b72ddff5369fa0ae55e8a3a4111fcf11a9e39900f69ac7c108cb77d42b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1901098e879289525472347a75035f27f515a1ddcea817c621511a74c2b0a2ff", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1700, "pfs": 18.9}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T09:46:08.647250+00:00", "source_receipt_sha256": "5e062b6c1f72f9456205b96fb0500a037a9973f9d6bbee27d85d41cbe1d58f07", "signed_final_at": "2026-12-17T09:46:22.306843+00:00", "delivered_ticket_sha256": "3efa55d1605e25d10ec7d29dea98dcaad17aa637ecd28f6f19b1f4092a00682c", "settled_ticket_sha256": "95675045c3a647fa48d663a850594bf12f24708ab7be9297276ac7a6cb4dd966"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 2, "T3I-L": 6, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 4, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 56.7, "profit_loss": -1300, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 56.7, "tickets": 30, "payout": 1700} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `97d679df9eebc1ac`／Learning State `b6103010d2ab`</sub>
