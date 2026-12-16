# 2026-12-16 SON_12 詳細反省（自動・実購入なし）

- 公式着順：3-1-7-11-10（上位3頭 [3, 1, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 3／2着 5／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "SON_12.r2", "ticket_sha256": "8e8d20e13d12d432dfd9148df80e45644812931969bac94bd653b2eefe460b2b", "frozen_at": "2026-12-16T15:53:09.039548+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 6／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "6291db3690ea052679539ddbe4a92edc9ae60a9df190371222c35ddee6cf83ea", "result_receipt_sha256": "cdca69a1508629d7219e6e35977889c5421c4ebd9bdb2abdc300d391cb2e6dce", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d58f193f69b59ce6c5114c2eeb5a5d3021ff2b32e40fe3991f2780690fbeda35", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 10940, "pfs": 76.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T06:56:22.180202+00:00", "source_receipt_sha256": "507f3c5ad0cdffdeb517ad7a9ac5315851d8c22849c53b79ddf458ced01306f2", "signed_final_at": "2026-12-16T06:56:33.870563+00:00", "delivered_ticket_sha256": "1f860d99bc3885b45fd4da1a0d6f31dd867c74411a62819286adf20e3729e8bd", "settled_ticket_sha256": "6291db3690ea052679539ddbe4a92edc9ae60a9df190371222c35ddee6cf83ea"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 6, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 1, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | {"status": "PASS", "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": true, "ordered_exact_ticket_coverag | >=30 races: MEC ordered-pair coverage already complete when roles hit | audit MEC coverage on frozen FINALs where W/P2 hit | ordered-pair conversion rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2f0960493cf4ae7c`／Learning State `ca5371666611`</sub>
