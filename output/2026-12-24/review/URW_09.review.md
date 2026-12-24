# 2026-12-24 URW_09 詳細反省（自動・実購入なし）

- 公式着順：3-1-9-10-11（上位3頭 [3, 1, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 12／2着 8／3着 9；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 100／返還 600／払戻 0／損益 -100／PFS 0.0%
- 参照：{"revision": "URW_09.r2", "ticket_sha256": "ec34f1bc3b2390cb489bf00d92c3aa9dd1f41a2b9177daf4831247b1d1fddbbb", "frozen_at": "2026-12-24T15:42:24.480081+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 8／2着 9／3着 11；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 1900／返還 1100／払戻 0／損益 -1900／PFS 0.0%
- 参照：{"final_receipt_sha256": "ea186bb50f00e16248623e8a68e74730fcf163cee4174667f304b26f4666577a", "result_receipt_sha256": "459dc3c1db6b5cd98e2207fd5726322b5cf0f7f32b0c28300af4a5412fdea6a4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "263a0ad37f7d339585a638ab5241a9f277edc067665b40edbe9aa5c80de66107", "signed_final_ticket_count": 168, "signed_final_total_investment": 16800, "signed_final_settlement": {"invest": 16800, "refund": 4800, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T06:45:34.484262+00:00", "source_receipt_sha256": "bbc18de44f69cc94b8712ed22b9de0a42b9f8ef709c148ab28b4837f9bf4791d", "signed_final_at": "2026-12-24T06:45:48.807117+00:00", "delivered_ticket_sha256": "e4068b3f6fd2b007c7859a83e7e1e5abdef6108f9533edd39f740f9e5a2bf8e8", "settled_ticket_sha256": "ea186bb50f00e16248623e8a68e74730fcf163cee4174667f304b26f4666577a", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [2]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 6, "T3I-L": 5, "HPI-L": 11}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 8, "second_pre_rank": 9, "third_pre_rank": 11, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 1, 9], "rescues": ["P2_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFIRMED |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -1900, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 8, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0754dc59cb101961`／Learning State `b2727cccddd6`</sub>
