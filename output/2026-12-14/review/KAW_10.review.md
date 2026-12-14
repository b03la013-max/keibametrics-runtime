# 2026-12-14 KAW_10 詳細反省（自動・実購入なし）

- 公式着順：2-9-3-1-8（上位3頭 [2, 9, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 2／3着 7；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_10.r2", "ticket_sha256": "f99af83164610b409eab1805daff65ef735ece6f7c8631267d4a67afb836b08c", "frozen_at": "2026-12-14T18:57:21.757332+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 6020／損益 3020／PFS 200.7%
- 参照：{"final_receipt_sha256": "c8708d7a6efd93f82a3695f7a63a220637ec0b02a28da25d4b889f3ed8839a6b", "result_receipt_sha256": "1dce04dcf96c8a15ce9e35eb1cf34f6e51e947ef5dd6755c078a48fc4eac5f9e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c11731b5c44f4cc6854989c3ed3936c65f5bfe65cb196af7969b357c4c965e80", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 42940, "pfs": 325.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T10:02:36.308520+00:00", "source_receipt_sha256": "a5ee429e56787ab770770a46ee2a62e993b7c82d713d63e70035cc5e73141030", "signed_final_at": "2026-12-14T10:02:48.632394+00:00", "delivered_ticket_sha256": "8ef1cc8e20bcbfe0c1ed6daf13ffc4895c69797d9fdbc588d1f4e72e902edc20", "settled_ticket_sha256": "c8708d7a6efd93f82a3695f7a63a220637ec0b02a28da25d4b889f3ed8839a6b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 9, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED"], "misses" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 200.7, "profit_loss": 3020, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5d50532df4f01b38`／Learning State `ea462d313c42`</sub>
