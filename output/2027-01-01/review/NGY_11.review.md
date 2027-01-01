# 2027-01-01 NGY_11 詳細反省（自動・実購入なし）

- 公式着順：7-3-5-6-4（上位3頭 [7, 3, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2610／損益 1910／PFS 372.9%
- 参照：{"revision": "NGY_11.r2", "ticket_sha256": "957988d108162ced86609e05299183cba9fac7254f56f957623f84482f84b0b5", "frozen_at": "2027-01-01T17:27:18.735642+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 6／2着 5／3着 2；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "069425143319d04c77efc6e05552a1998cb9e73305811f7af73c24fbc7400a62", "result_receipt_sha256": "aa8cb06e64426e778d1c07d86b67bada5f98d138c7ff3346902f62f0568a29b5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b1dafab4e740e07ac88b126403f360d53409a8ad232e0e4195fcfd7df848a4ef", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T08:29:23.049558+00:00", "source_receipt_sha256": "dbed388f786f529ec8383063f0560360af361ee28f3cb091c913176c7c59102f", "signed_final_at": "2027-01-01T08:29:30.264738+00:00", "delivered_ticket_sha256": "f2e5c8dfb8307c7d87f2b917d201c3dcd6a1690eaadf96999da830497aa79f35", "settled_ticket_sha256": "069425143319d04c77efc6e05552a1998cb9e73305811f7af73c24fbc7400a62", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 7, "HPI-L": 5}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ヴァルドグラース）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 6, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 3, 5], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": ["WINNER_ROLE_ |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 6, "alternative_signals_that_had_winner_top": ["PAPER ◎ was the winner"]} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `968dd42b3f84a7f5`／Learning State `ab5731040ecb`</sub>
