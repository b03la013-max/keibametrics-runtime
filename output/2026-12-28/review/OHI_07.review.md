# 2026-12-28 OHI_07 詳細反省（自動・実購入なし）

- 公式着順：13-9-10-8-5（上位3頭 [13, 9, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 False；Pair条件付き3着 True
- 投資 800／返還 0／払戻 3560／損益 2760／PFS 445.0%
- 参照：{"revision": "OHI_07.r2", "ticket_sha256": "edb0fcdf718f92452978a05a5d7536fd382fe3f16ebb57e92f6b392441f5ae1e", "frozen_at": "2026-12-28T18:12:22.127919+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 7690／損益 1690／PFS 128.2%
- 参照：{"final_receipt_sha256": "c73e2fb803ab458060eaf5a5e5ecd60394f1c90875d8fb788e9c83518dcd3257", "result_receipt_sha256": "224bd3cd1ccaf2c5891649a3276edaae4feeb9d64554bc6e9fbbd78174b48e7d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "16f1adc5b685fbcc60e7636f5c6b06505eb3b0f4a1b93072fc80188b61fe327e", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 7690, "pfs": 42.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-28T09:28:13.633176+00:00", "source_receipt_sha256": "4f8cfcaa4168b9029f8e719d0d41e4d5f75e070ebda2021ff6125f936928b783", "signed_final_at": "2026-12-28T09:28:30.905410+00:00", "delivered_ticket_sha256": "597644ebb19897d65efbf7ff0211648c0c23b7beae14d2e5d416acaad7aa35eb", "settled_ticket_sha256": "c73e2fb803ab458060eaf5a5e5ecd60394f1c90875d8fb788e9c83518dcd3257", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補6頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [13, 9, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 128.2, "profit_loss": 1690, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9ced9074f71f661f`／Learning State `1aaceeced35e`</sub>
