# 2026-12-04 KSM_10 詳細反省（自動・実購入なし）

- 公式着順：4-8-6-3-2（上位3頭 [4, 8, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 6／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_10.r2", "ticket_sha256": "e4f3efdcceba2d37ad51009bd966e28bcf6520fac18e5f9e50bfb23f1d28428c", "frozen_at": "2026-12-04T14:25:20.343883+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 6／2着 5／3着 1；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 7490／損益 1490／PFS 124.8%
- 参照：{"final_receipt_sha256": "a9bd6fa9f5df12c364c2652ea3a31e2c467f1b363e43213360c9e9ddce609eff", "result_receipt_sha256": "aef7f59af42b307fe163519da58487f5a1163411e70d80752648ae5d6e46651f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a2ed2eb90d4b0c3f0c1337ca7d6f26cad61141d599371f81a28543e57cc4c0f4", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T06:02:42.182693+00:00", "source_receipt_sha256": "601ae0b3f71f00bbac9f1f8a125be650143cecd1224412b40674a6a7f979788c", "signed_final_at": "2026-12-04T06:02:53.962716+00:00", "delivered_ticket_sha256": "4dbb83e77f843c6e782885ff2abcbb1c8b87e44a9f7e6aea7cd5d93bcc1ed8fd", "settled_ticket_sha256": "a9bd6fa9f5df12c364c2652ea3a31e2c467f1b363e43213360c9e9ddce609eff"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 6, "T3I-L": 6, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 6, "second_pre_rank": 5, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 8, 6], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 124.8, "profit_loss": 1490, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 6, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c59ff74cd9836c79`／Learning State `1d486b7f2ec3`</sub>
