# 2026-12-31 KSM_07 詳細反省（自動・実購入なし）

- 公式着順：2-4-7-8-6（上位3頭 [2, 4, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 4／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_07.r2", "ticket_sha256": "214f2619f80eb58df0fe0ffcb6c8a4cfd57b123fa5d5b45c5693f2d9c9cf823d", "frozen_at": "2026-12-31T12:57:08.965480+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 12560／損益 6560／PFS 209.3%
- 参照：{"final_receipt_sha256": "d7a35a199173541ad457c4c7b69010f4facb2e388c2eaf96acf273b6e952336b", "result_receipt_sha256": "f5cc4c9b3d31d615cf735cf20fde808f586a4618f067bea53a8eb0a8788c15ed", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7bbde07b31cfda8858b342ea17840a058ae15d83933572542e162be95a5c6e00", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 12560, "pfs": 119.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T04:00:12.109371+00:00", "source_receipt_sha256": "01c56a2645a835cc73b96d02625a90569c414ddca1d195ad71f8e971561594d5", "signed_final_at": "2026-12-31T04:00:19.584390+00:00", "delivered_ticket_sha256": "b181b92671c8a26bf99a034a5c16dd49e4ade6f22934a9cc8f09336e5cf179d1", "settled_ticket_sha256": "d7a35a199173541ad457c4c7b69010f4facb2e388c2eaf96acf273b6e952336b", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 4, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 209.3, "profit_loss": 6560, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `914325643f104fb8`／Learning State `ae33a7ebaade`</sub>
