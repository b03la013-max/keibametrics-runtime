# 2026-12-20 SAG_09 詳細反省（自動・実購入なし）

- 公式着順：5-8-7-2-3（上位3頭 [5, 8, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 4080／損益 3280／PFS 510.0%
- 参照：{"revision": "SAG_09.r2", "ticket_sha256": "09c5a9e0337ed066ba78296f2a6ac39b09f3e8d7b7120b94b57b5ae78580680f", "frozen_at": "2026-12-20T18:58:28.875186+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 210／損益 -5790／PFS 3.5%
- 参照：{"final_receipt_sha256": "462540580244a73955d2106ae7db0f43697c79625b2128ebf2ecc104cacb094d", "result_receipt_sha256": "247a3a5508521dfa78bcf75e0b11c3f64e453fb1c0c5b6c6b6a74595ac3ef2eb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7eb0bdc2795ca39332beb7f5d18879eb5785d88c3f4ecc164ade736ddde0415f", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 6490, "pfs": 49.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T10:31:09.387311+00:00", "source_receipt_sha256": "f6eb8c04152cd83bd0e5cf0346b81ff9d286efd7b966cb3bee4fb2f8f790a6b3", "signed_final_at": "2026-12-20T10:31:23.544465+00:00", "delivered_ticket_sha256": "327cde831087062c4ab92c2eef1e51f73fe4ffc48c8f5673261bf8e72ef67581", "settled_ticket_sha256": "462540580244a73955d2106ae7db0f43697c79625b2128ebf2ecc104cacb094d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（グランワールド）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 8, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 3.5, "profit_loss": -5790, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 3.5, "tickets": 60, "payout": 210} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bb7d6857d1dc1f1f`／Learning State `b3156770c6ad`</sub>
