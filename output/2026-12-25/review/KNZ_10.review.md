# 2026-12-25 KNZ_10 詳細反省（自動・実購入なし）

- 公式着順：4-1-5-3-7（上位3頭 [4, 1, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 5／2着 4／3着 9；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_10.r2", "ticket_sha256": "8b861ad36dfa29de6a8af378f037f4642a0b0a99bb934f22dd32c96ed5e20065", "frozen_at": "2026-12-25T16:42:24.316508+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 8／2着 3／3着 10；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "80d2da1b1c17c0d8ede0f7a82da04a1c5c6bf0cbf967dc8736fdbbef080e75bd", "result_receipt_sha256": "f4e04e8d98458f85efbe04361baf4232bd0fb45f1957e23dee34e1e5a7fa3440", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2ab9a9653493fcd5b6ce17b586485dd41a83dc15460f13c327fb3d57aecd6ce8", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T07:44:32.559970+00:00", "source_receipt_sha256": "2f0da624857bc15646ad91478eb94654bb542f93305c6f05fd53443fa6a04648", "signed_final_at": "2026-12-25T07:44:44.946157+00:00", "delivered_ticket_sha256": "6b71158b4c4b57a333127b7cca25ae176cc1866db3780c1e5a482d1407a9e821", "settled_ticket_sha256": "80d2da1b1c17c0d8ede0f7a82da04a1c5c6bf0cbf967dc8736fdbbef080e75bd", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 7, "TPI-L": 7, "SRI-L": 8, "T3I-L": 9, "HPI-L": 6}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 8, "second_pre_rank": 3, "third_pre_rank": 10, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 1, 5], "rescues": [], "supports": ["P2_ROLE_CONFIRMED"], "misses": [" |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 8, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `be9cc9e00d686d32`／Learning State `af4e155e567c`</sub>
