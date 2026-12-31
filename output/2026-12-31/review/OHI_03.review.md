# 2026-12-31 OHI_03 詳細反省（自動・実購入なし）

- 公式着順：3-6-10-5-9（上位3頭 [3, 6, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 5／2着 3／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_03.r2", "ticket_sha256": "f48e3b2036027a3d3f79d5ab9f34fb2cc9a84b2203b1a4d8474e25e64f3160af", "frozen_at": "2026-12-31T11:27:19.343402+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 88850／損益 82850／PFS 1480.8%
- 参照：{"final_receipt_sha256": "5ec0efe26ce8cc9cc76b3877ed8d18da22ed6d19bd2e087f4575ada40a17dd36", "result_receipt_sha256": "59a68f7721097d9fa5740ebfb2dc0872c8d219856664f0d197636f7340da87e7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b99c545b181ba047c6d46c28ac59b448374f084601a61ae72fc22bb627fbd129", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 86270, "pfs": 653.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T02:32:25.487536+00:00", "source_receipt_sha256": "1df1da94ce1b26ca0e5d094948f4d23101e56b09d8394bca751acc9fe7475f86", "signed_final_at": "2026-12-31T02:32:34.071868+00:00", "delivered_ticket_sha256": "e804485e23426a4200d8333494697aee967884b3f42f6c4b676e6eda9cdeb6ac", "settled_ticket_sha256": "5ec0efe26ce8cc9cc76b3877ed8d18da22ed6d19bd2e087f4575ada40a17dd36", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 3, "T3I-L": 7, "HPI-L": 6}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 6, 10], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 1480.8, "profit_loss": 82850, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e5a6e876c60737bf`／Learning State `826e6fb1d5d0`</sub>
