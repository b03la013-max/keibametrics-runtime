# 2026-12-01 OHI_10 詳細反省（自動・実購入なし）

- 公式着順：1-3-5-15-9（上位3頭 [1, 3, 5]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2

## PAPER

- 1着の事前順位 2／2着 3／3着 8；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_10.r2", "ticket_sha256": "d001585beef8f278f15d6189520dd6dace9702268fff1aba7c5cf1fa3291a8af", "frozen_at": "2026-12-01T18:45:10.228119+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 16／2着 5／3着 15；W False・P2 True・P3 True
- Top3捕捉 0／Top4捕捉 0；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "365c0e1c3cf5dfd4033df0b6ddf991b3ef4f33140335d130c64939be32902295", "result_receipt_sha256": "e68787881f068e51dc259c6f2790e81c2b53684a190dab53d3eae9b09584dfc6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fe596c511c2f85d0a9549adb4c9df291ad2184efbd7ed18aad9e5e695abbdf1a", "signed_final_ticket_count": 204, "signed_final_total_investment": 20400, "signed_final_settlement": {"invest": 20400, "refund": 0, "effective_invest": 20400, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T10:20:12.104307+00:00", "source_receipt_sha256": "4de6e1069fc2d3cd53f8ba00b913b3950b49201960a1ffbe8fc75c0c455d262d", "signed_final_at": "2026-12-01T10:20:27.417157+00:00", "delivered_ticket_sha256": "e61e95bb63156c5a33291520a667ac6d421ec11357ab9f70ae44c2ab70a5bba4", "settled_ticket_sha256": "365c0e1c3cf5dfd4033df0b6ddf991b3ef4f33140335d130c64939be32902295"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 16, "TPI-L": 16, "SRI-L": 16, "T3I-L": 16, "HPI-L": 16}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 16, "second_pre_rank": 5, "third_pre_rank": 15, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 3, 5], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | ISSUE | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_ |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 16, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8d535b422e65d7e3`／Learning State `e1219308e06d`</sub>
