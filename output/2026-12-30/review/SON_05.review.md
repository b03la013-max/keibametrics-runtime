# 2026-12-30 SON_05 詳細反省（自動・実購入なし）

- 公式着順：10-7-8-6-4（上位3頭 [10, 7, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 7；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_05.r2", "ticket_sha256": "ea4de91d610142f56761129a0abf1637232e69c9e1eaa0b4d0d0f287c773b222", "frozen_at": "2026-12-30T12:04:50.414035+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1560／損益 -4440／PFS 26.0%
- 参照：{"final_receipt_sha256": "d81341059f6f59cc2c5594d9a5fb1567a778ec5dbcd3382922b801a3007945b2", "result_receipt_sha256": "e92be204c0d5b6950fe885f3b2e7510027a9407ffd9caf998b41c49819c28c60", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d49277f6272c2fbbc94f3e3ec3811bbf8fb2c0e7a4160f858c3123804256d07c", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 5920, "pfs": 44.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T03:13:07.967487+00:00", "source_receipt_sha256": "6f598936adb67f2873e6ccaf35727b0ef7300acc5f29e98eb9a273f8c72ae3e8", "signed_final_at": "2026-12-30T03:13:15.633671+00:00", "delivered_ticket_sha256": "c0ab737db0bf90cdae9fdba895b93e36fdc1cc3120cec3fc3e01d896f1277aaf", "settled_ticket_sha256": "d81341059f6f59cc2c5594d9a5fb1567a778ec5dbcd3382922b801a3007945b2", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 1, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（マリアウェリナ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 26.0, "profit_loss": -4440, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 26.0, "tickets": 60, "payout": 1560} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fd9d3efb17bd9fb4`／Learning State `b6bc1867bbf5`</sub>
