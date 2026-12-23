# 2026-12-23 NGY_10 詳細反省（自動・実購入なし）

- 公式着順：11-10-2-7-9（上位3頭 [11, 10, 2]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 3／2着 8／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_10.r2", "ticket_sha256": "48b87747e74818d594d50fb58509c8821e8449e360dc754d4060a950a9ae663b", "frozen_at": "2026-12-23T18:51:16.596767+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 7／3着 9；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "b1c20e506a0535e2ae5d4d266d6950a900e757e5a553865eb49e5c7c5ee5ffe0", "result_receipt_sha256": "f09b37f98e6e697177be4463908a1a5c119935e659e543d736c4b8004c24f037", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1a0f3c15375245f5dcd7a76f02124fec569765e169d8fadb6f86ff7910e71036", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T10:04:11.757124+00:00", "source_receipt_sha256": "7912938bc2c35fa273250b0ccb42bffdcae3ab4b47982196a80780848070d9d6", "signed_final_at": "2026-12-23T10:04:21.060690+00:00", "delivered_ticket_sha256": "eda7740cd26b12680009fbc72d5d6acc6ff317f0d30b55a290e51e180ba6fab7", "settled_ticket_sha256": "b1c20e506a0535e2ae5d4d266d6950a900e757e5a553865eb49e5c7c5ee5ffe0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 9, "HPI-L": 3}, "ruled_neutral_share": 0.106} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 7, "third_pre_rank": 9, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 10, 2], "rescues": ["P2_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFIRM |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f0e3cfe94ba0d43a`／Learning State `86b5944f6832`</sub>
