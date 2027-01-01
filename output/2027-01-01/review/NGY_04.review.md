# 2027-01-01 NGY_04 詳細反省（自動・実購入なし）

- 公式着順：5-10-3-4-8（上位3頭 [5, 10, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 340／損益 -360／PFS 48.6%
- 参照：{"revision": "NGY_04.r2", "ticket_sha256": "c70d22b101e5f09485d8cf1cdb7679881b214d87522ea3bb6bce1a251b6c8c93", "frozen_at": "2027-01-01T13:22:20.576499+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1680／損益 -4320／PFS 28.0%
- 参照：{"final_receipt_sha256": "62da59d9e77790b4d3a081c2d207561ff76780d0c09b5b973a4cbc443184ee91", "result_receipt_sha256": "f85a57ca0c9e3c4fc1605934f3135fbb1987f0b63807f71e7e8414281f7ae33c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d76428919b8abadfd7e0628e77cb75f5a984dc6c9cb9ac7a45f23a295a2e3373", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1680, "pfs": 12.7}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T04:24:43.257239+00:00", "source_receipt_sha256": "5ccbe1bcdde93070d42b1f48a495669397f93a4e1f44598caa1c79c37cb6e5a0", "signed_final_at": "2027-01-01T04:24:51.825080+00:00", "delivered_ticket_sha256": "f725f6ab9f64a99966e4b6c5d2ac1aada8489a29f93fa6dbba6486457651c898", "settled_ticket_sha256": "62da59d9e77790b4d3a081c2d207561ff76780d0c09b5b973a4cbc443184ee91", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [7]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 10, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 28.0, "profit_loss": -4320, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 28.0, "tickets": 60, "payout": 1680} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c4009f3bcdc04476`／Learning State `c1e23f9f3c1e`</sub>
