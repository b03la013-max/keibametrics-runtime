# 2026-11-29 KNZ_05 詳細反省（自動・実購入なし）

- 公式着順：7-2-1-6-5（上位3頭 [7, 2, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1300／損益 600／PFS 185.7%
- 参照：{"revision": "KNZ_05.r2", "ticket_sha256": "7ed28072babe8fa2042a71e3fb6f0d97fcfb38d3f0964da800e785783a954b44", "frozen_at": "2026-11-29T15:20:09.226038+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2160／損益 -3840／PFS 36.0%
- 参照：{"final_receipt_sha256": "a479b32d4df6ad9cb639f26c5c6e49069f749646963292967e92dd91e5d26dac", "result_receipt_sha256": "250c4fcf4c74d90f168f32ebb64744e1fb12d6a6b70ab9255f7e90e4d85aa7b4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e7cb7bd25f6dedf18d771478423bd59b682e5fb4248377d70c39cfcd24ba96af", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 2160, "pfs": 24.0}, "effective_revision": "REVISION_1", "source_at": "2026-11-29T06:23:11.279484+00:00", "source_receipt_sha256": "46ac6fd61bab7938f4af4f44ad639fab6c7acfebc6e86024b0d0f15feabe9ee5", "signed_final_at": "2026-11-29T06:23:20.868952+00:00", "delivered_ticket_sha256": "c4a3cecea3f586b374a5978023378c740f175c854093b957087951e12578ae4c", "settled_ticket_sha256": "a479b32d4df6ad9cb639f26c5c6e49069f749646963292967e92dd91e5d26dac"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ケーズグロリア）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 2, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 36.0, "profit_loss": -3840, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 36.0, "tickets": 60, "payout": 2160} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `06c6f8d584df2ac0`／Learning State `64cad8083d73`</sub>
