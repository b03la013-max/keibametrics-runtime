# 2026-11-29 KOC_07 詳細反省（自動・実購入なし）

- 公式着順：1-9-8-3-7（上位3頭 [1, 9, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 840／損益 140／PFS 120.0%
- 参照：{"revision": "KOC_07.r2", "ticket_sha256": "3a8b46cd4a3ded7f5b962fa86ee1cdcfa660c3016d9066bbc396990de789bd38", "frozen_at": "2026-11-29T17:35:02.343120+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2040／損益 -3960／PFS 34.0%
- 参照：{"final_receipt_sha256": "4e2b1c23a5ae0b82f27de980e8c73c17d9f09c31d68f0a03ee21300a7339c63d", "result_receipt_sha256": "5429d4d8c1f7f32d5760e5f8a6a18f418de05dda852b0d96bcca61909d2077b7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "aa6b8402787782506a019a8574a31cdca417dd1027bc75d2e05d68b83df2656d", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 2040, "pfs": 17.0}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T09:10:04.844797+00:00", "source_receipt_sha256": "904c525e84364d8e476177aeb65d7313bde79a5a51cfc23877bcc796a0e3e73b", "signed_final_at": "2026-11-29T09:10:15.327527+00:00", "delivered_ticket_sha256": "e0701514f600991b68bd0290c2cc355cb66b70bc933e9a1febcb74f8f473ec67", "settled_ticket_sha256": "4e2b1c23a5ae0b82f27de980e8c73c17d9f09c31d68f0a03ee21300a7339c63d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ヒデノブルースカイ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 9, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 34.0, "profit_loss": -3960, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 34.0, "tickets": 60, "payout": 2040} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3c7c539cb518e303`／Learning State `afecb72dedbb`</sub>
