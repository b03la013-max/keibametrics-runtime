# 2026-12-21 SAG_01 詳細反省（自動・実購入なし）

- 公式着順：3-4-5-2-6（上位3頭 [3, 4, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 5／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 1600／返還 0／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"revision": "SAG_01.r2", "ticket_sha256": "5a6d2ce99852514af82c608c5ade8ec928ecf0a7f0fb1e10097c6a6d003ca8ed", "frozen_at": "2026-12-21T14:12:34.400142+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 48750／損益 42750／PFS 812.5%
- 参照：{"final_receipt_sha256": "6a7b45b554f9e4b2fabd7e44df7fbe96a6781b300f084ddfafb66e02930ab156", "result_receipt_sha256": "2cea4556fae734d8c5665309413d0cbf74f0da251c8a1f630a49e8431133ac4d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a61d1d27ef312b2b3a8660ce4a70e8a1a42ce60cccc18c0fd0495d646987aadb", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 48750, "pfs": 406.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T05:36:08.885954+00:00", "source_receipt_sha256": "268d55813c4dd95c129cb521ad44c0717366f1bed5e1b11d7fbe463f5a5aea1f", "signed_final_at": "2026-12-21T05:36:18.862241+00:00", "delivered_ticket_sha256": "9df93441f5d6e16bc6c39894dc6a50ce539f30c4d45116994c79c37a7cc70ce7", "settled_ticket_sha256": "6a7b45b554f9e4b2fabd7e44df7fbe96a6781b300f084ddfafb66e02930ab156"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 1, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 4, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 812.5, "profit_loss": 42750, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f97f81a8eac7b399`／Learning State `f47bec8c6a5e`</sub>
