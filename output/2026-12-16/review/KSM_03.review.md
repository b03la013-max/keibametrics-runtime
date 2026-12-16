# 2026-12-16 KSM_03 詳細反省（自動・実購入なし）

- 公式着順：3-1-5-2-6（上位3頭 [3, 1, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 6／2着 7／3着 4；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 400／返還 300／払戻 0／損益 -400／PFS 0.0%
- 参照：{"revision": "KSM_03.r2", "ticket_sha256": "f9119b55aa8b61766c7a510e8a5a074baa3872b71beed93cd6f6a7e68f3dd654", "frozen_at": "2026-12-16T11:17:07.460516+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 7／3着 2；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 1500／返還 1500／払戻 0／損益 -1500／PFS 0.0%
- 参照：{"final_receipt_sha256": "ae77331d945b3655a50279833d9fa0c90c43ea13666b6754509cc35d6469d2f3", "result_receipt_sha256": "35264b1a86cc0943f0f5ad7e112befbc19a5151d207e7dc02dad94ae7b2b384b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "171fe84a1f306271b4908fede3db16d7c7f6e3cdc6cb2bfc05ce259cca6e06c3", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 5700, "effective_invest": 4800, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T02:20:16.230595+00:00", "source_receipt_sha256": "28e8794083d19710490390f17efb2da16d2c3bd9a41fff2509e1eb875c38c95c", "signed_final_at": "2026-12-16T02:20:28.548205+00:00", "delivered_ticket_sha256": "20b200c46ca95efc5747436d689d7e77cd3e28a3c1568ce4a143208e8adb1a13", "settled_ticket_sha256": "ae77331d945b3655a50279833d9fa0c90c43ea13666b6754509cc35d6469d2f3"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 4, "HPI-L": 6}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ノーブルラホーヤ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 7, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 1, 5], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -1500, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7ff7d3fd878b5036`／Learning State `829c4a6a596f`</sub>
