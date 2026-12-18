# 2026-12-18 SON_02 詳細反省（自動・実購入なし）

- 公式着順：3-2-4-1-5（上位3頭 [3, 2, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 5／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 600／返還 0／払戻 1140／損益 540／PFS 190.0%
- 参照：{"revision": "SON_02.r2", "ticket_sha256": "d5338ffc4780c48c083214c36f3edf80e63b03591a844d767b718b803a9ac10a", "frozen_at": "2026-12-18T10:31:26.405847+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 3／3着 1；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 4800／返還 0／払戻 0／損益 -4800／PFS 0.0%
- 参照：{"final_receipt_sha256": "000d699637ec5f060f62dcca7601f2375ff97bf1cbffe57a8536e8d9fa59f202", "result_receipt_sha256": "ff6c4d9d0d15419624cd4d8cc4cfb9cff37640098893ee64e88b15353163c47b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "36d14a31f04cb969510d5fabcc6a3f681292786b1aab852ae23d3218f3019374", "signed_final_ticket_count": 48, "signed_final_total_investment": 4800, "signed_final_settlement": {"invest": 4800, "refund": 0, "effective_invest": 4800, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T02:01:07.307102+00:00", "source_receipt_sha256": "1bbe02977c59bff32d2d9e847505f188e154c2002212bed02fa1f245011fc18f", "signed_final_at": "2026-12-18T02:01:17.765961+00:00", "delivered_ticket_sha256": "c70156979e04ba95fedccdd778e46d2bdd265f82e75b5b752620f853b56d627b", "settled_ticket_sha256": "000d699637ec5f060f62dcca7601f2375ff97bf1cbffe57a8536e8d9fa59f202"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 4, "SRI-L": 4, "T3I-L": 5, "HPI-L": 3}, "ruled_neutral_share": 0.248} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -4800, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 48} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.248} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `2fac23f164fe407a`／Learning State `73cdaaf11cb1`</sub>
