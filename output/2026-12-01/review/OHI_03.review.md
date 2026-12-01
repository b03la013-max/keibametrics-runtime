# 2026-12-01 OHI_03 詳細反省（自動・実購入なし）

- 公式着順：5-10-1-8-4（上位3頭 [5, 10, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1030／損益 -570／PFS 64.4%
- 参照：{"revision": "OHI_03.r2", "ticket_sha256": "007a1dded0ea0d678f5a25fbc40614c5cd2286d18ed4e942e14ed1039423b6c1", "frozen_at": "2026-12-01T14:50:01.399615+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 9390／損益 3390／PFS 156.5%
- 参照：{"final_receipt_sha256": "cd9f52bdf11fc5a1a17e2f0538ca2e96be18050ba31b7d0518416e5349ae1459", "result_receipt_sha256": "19752efeba575f118553b13ba15bc8be9c2197a7aa703b7982012d711e31abde", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "be3d9ff8250a209e797b52218bb36a796be117ba8db470845e0ec36b07a8ca7e", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 9390, "pfs": 71.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T06:26:09.665498+00:00", "source_receipt_sha256": "54743b3925c8cfc6e73fd3e07d7da16493cd7ec9bb017b16d5e812bfea594109", "signed_final_at": "2026-12-01T06:26:21.200353+00:00", "delivered_ticket_sha256": "ed907b8b16bb510d9d32f26bf7f8e59ca7b0b794bbfd6c77af24b28b18a9783b", "settled_ticket_sha256": "cd9f52bdf11fc5a1a17e2f0538ca2e96be18050ba31b7d0518416e5349ae1459"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 10, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 156.5, "profit_loss": 3390, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a167c9fe6d2d9771`／Learning State `cf8e1bcdb289`</sub>
