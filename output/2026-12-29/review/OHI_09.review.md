# 2026-12-29 OHI_09 詳細反省（自動・実購入なし）

- 公式着順：6-7-14-5-8（上位3頭 [6, 7, 14]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 6／2着 7／3着 4；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_09.r2", "ticket_sha256": "f54555f4d1d7b3f8a6c838961247fb4f11200dc64c5ef61e6c494ec108ab8b99", "frozen_at": "2026-12-29T15:10:07.309510+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 49350／損益 43350／PFS 822.5%
- 参照：{"final_receipt_sha256": "08fedfc557525ce12058eb5047df8345166a46f35b270a80f3c7309d9817b261", "result_receipt_sha256": "ce6c4ca2460071f8f9fb49786f220c51f3cd8fc6a584066fb14e22088e9a0309", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0b23a45a92f69630a457d2d4a8436b046982a6d31c4110b078e9559d97940dbf", "signed_final_ticket_count": 192, "signed_final_total_investment": 19200, "signed_final_settlement": {"invest": 19200, "refund": 0, "effective_invest": 19200, "payout": 509060, "pfs": 2651.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T06:19:20.968927+00:00", "source_receipt_sha256": "954cfdba8571915688c44753b7645f480203739fa49be4dc557d8c7b4e4252fc", "signed_final_at": "2026-12-29T06:19:33.901618+00:00", "delivered_ticket_sha256": "c435acceb82f28bc61514460b63e64b2ba06585cbdd028f83ca74fe7dcc20ae3", "settled_ticket_sha256": "08fedfc557525ce12058eb5047df8345166a46f35b270a80f3c7309d9817b261", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 4, "SRI-L": 2, "T3I-L": 9, "HPI-L": 9}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 7, 14], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 822.5, "profit_loss": 43350, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d23b98a982aee221`／Learning State `1617fed56a29`</sub>
