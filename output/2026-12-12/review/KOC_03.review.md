# 2026-12-12 KOC_03 詳細反省（自動・実購入なし）

- 公式着順：4-11-10-3-6（上位3頭 [4, 11, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 4／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 390／損益 -1210／PFS 24.4%
- 参照：{"revision": "KOC_03.r2", "ticket_sha256": "b95f3411c9ad62b1c0d0158af3d056f5bb4573d078a02a9252bff9d95e960bff", "frozen_at": "2026-12-12T15:20:11.794237+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 16500／損益 13500／PFS 550.0%
- 参照：{"final_receipt_sha256": "f9a28f3475e52978b1550a82a2eb259dbf2ebbdd61ef82cb771607c6ce036fef", "result_receipt_sha256": "76d619a46338b797789d0866bcd5d997e2d3ac9db706853a51ff4a0756592bf9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7e6b43fde725f9862be29b66d39f0cf5a9484673452185132f3658f74b7a4b66", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 16500, "pfs": 114.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-12T06:21:42.813629+00:00", "source_receipt_sha256": "751a3d15374015d606035479e59de273dfa70328314989fedbc5393ae30fcb03", "signed_final_at": "2026-12-12T06:21:55.263262+00:00", "delivered_ticket_sha256": "499b0e024921436ee7b8ed2d2b25218c3befadf98b10f2373d544feaaf8d1195", "settled_ticket_sha256": "f9a28f3475e52978b1550a82a2eb259dbf2ebbdd61ef82cb771607c6ce036fef"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 11, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 550.0, "profit_loss": 13500, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ffdb8772deb06db4`／Learning State `775413850ee1`</sub>
