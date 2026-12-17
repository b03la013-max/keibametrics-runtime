# 2026-12-17 KAW_01 詳細反省（自動・実購入なし）

- 公式着順：7-12-11-3-8（上位3頭 [7, 12, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 7／2着 4／3着 9；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "KAW_01.r2", "ticket_sha256": "8926320ed52015e4e8f79882db3f08d02b3e28a0fc58f34c5a838442e3ea5c4e", "frozen_at": "2026-12-17T14:12:36.812686+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 11／2着 7／3着 5；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "ed02498f8bbf13d8fab500c77090d29857a073e9ebe6e298df05591f9e509b8e", "result_receipt_sha256": "60e1027125eb6cd3eb7bb4cf697162c314876335d0366b7150edaea268c483de", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d2d253d77f8b54f38b24450a8f8be7d24959950f2a3b0221dbb55456dd239d0c", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T05:37:11.627437+00:00", "source_receipt_sha256": "b0b1a5150c7b08f8baa591a7962c2144d4dfd2bb9d69902ee6e8aea1d1d1a0a1", "signed_final_at": "2026-12-17T05:37:28.351983+00:00", "delivered_ticket_sha256": "e74a7f8bd01ab3d9d20592d5aa8fdc032fb2e5aaa0203dede62524091258aa92", "settled_ticket_sha256": "ed02498f8bbf13d8fab500c77090d29857a073e9ebe6e298df05591f9e509b8e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 12, "TPI-L": 11, "SRI-L": 12, "T3I-L": 12, "HPI-L": 10}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（クリップクロップ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 11, "second_pre_rank": 7, "third_pre_rank": 5, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 12, 11], "rescues": ["P2_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFIRM |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 11, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2bb2666790ffe5e3`／Learning State `09b776e29c72`</sub>
