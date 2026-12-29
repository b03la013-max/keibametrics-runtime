# 2026-12-29 KOC_01 詳細反省（自動・実購入なし）

- 公式着順：2-5-3-4-6（上位3頭 [2, 5, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 240／損益 -460／PFS 34.3%
- 参照：{"revision": "KOC_01.r2", "ticket_sha256": "f8d0757f462b154df518b67c8e01741fd2975891ffc4d4e06b0e6b02f86832c6", "frozen_at": "2026-12-29T14:23:22.182296+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 5／3着 2；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "08cbd03f44b340f034e3b5f2a2e9c1a9c43440f9b78b022737975ba3ce9996d8", "result_receipt_sha256": "7a6190571978a8d5c8fb60333bcc9ed20cfe5094310b73608c301ecefe2a2acd", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "beda2e5022b265ecabae79d1d8406dc21923fdba7d0ac02a30668d187e01a2d4", "signed_final_ticket_count": 75, "signed_final_total_investment": 7500, "signed_final_settlement": {"invest": 7500, "refund": 0, "effective_invest": 7500, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T05:36:12.078283+00:00", "source_receipt_sha256": "2f3b3753956995013f852f13fa29af618f3a52e90bd103ce7f7faa486d2fa4d4", "signed_final_at": "2026-12-29T05:36:19.102633+00:00", "delivered_ticket_sha256": "0e4116fff15bf46a3486bfcac0589de4e7aedd214950c1d418b4f80e83d88745", "settled_ticket_sha256": "08cbd03f44b340f034e3b5f2a2e9c1a9c43440f9b78b022737975ba3ce9996d8", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 6, "HPI-L": 5}, "ruled_neutral_share": 0.31} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 3], "rescues": [], "supports": ["P3_ROLE_CONFIRMED", "ORDERED_PAIR_CONFIRMED"] |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": ["PAPER ◎ was the winner"]} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.31} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `09bb984113d2a274`／Learning State `00fb8d7fce7a`</sub>
