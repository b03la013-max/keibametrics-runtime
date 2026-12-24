# 2026-12-24 OHI_06 詳細反省（自動・実購入なし）

- 公式着順：2-9-1-6-7（上位3頭 [2, 9, 1]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 870／損益 170／PFS 124.3%
- 参照：{"revision": "OHI_06.r2", "ticket_sha256": "0c33a8126129fee779b15c8e1fa1f6c787b99f229f64c484a977a82e2e06ca0d", "frozen_at": "2026-12-24T17:07:20.983676+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 6320／損益 3320／PFS 210.7%
- 参照：{"final_receipt_sha256": "894bf446927d4d69dd99fee233d1da9b8c6c656d5bea2c56a5277af4bca47310", "result_receipt_sha256": "b857f06e3f95b12f65992f7f20f37cd732b04d99a6125e000651ceae27689799", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "db30ee60e31875ae07dfb38e6cda703c27ccad98b5d26e870bba57e7adecd20e", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 5590, "pfs": 42.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T08:16:08.485252+00:00", "source_receipt_sha256": "ad84151c6622b15b132dd8c81c0292b3a938b45b3f9062641470d27b0134cfae", "signed_final_at": "2026-12-24T08:16:21.233574+00:00", "delivered_ticket_sha256": "bf72e403c082c4da84e0f132cdf26b81f67b37f5286557e20628c3fbaf4a25c8", "settled_ticket_sha256": "894bf446927d4d69dd99fee233d1da9b8c6c656d5bea2c56a5277af4bca47310", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 9, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 210.7, "profit_loss": 3320, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `6503f7655d769e16`／Learning State `5dc4ffb2fef1`</sub>
