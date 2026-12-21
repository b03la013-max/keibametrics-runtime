# 2026-12-21 MIZ_02 詳細反省（自動・実購入なし）

- 公式着順：5-9-6-1-3（上位3頭 [5, 9, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 3／2着 7／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "MIZ_02.r2", "ticket_sha256": "4fb59761896cf34ca6d3986a83e1371ed5f2ed997a490d594a405c0d92994e3a", "frozen_at": "2026-12-21T10:25:05.536600+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 10／2着 7／3着 5；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "3e51a298276bf48563abc4ec6b6ef38800df5e2822146e6377e9f803d6c0e174", "result_receipt_sha256": "8df2e6fe6385aaa5290b87d387661dbbeb1f07261c32d0a53c664bdc2dfab91c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2bb96a2c430b960f38e69973eb8d63fb0dd9832755cf355cf65327fd857e62d0", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T01:57:09.180492+00:00", "source_receipt_sha256": "319d4b5a096569cf2bcd6904b0a9ba5e88def49b5b206b11f5a7d30329388159", "signed_final_at": "2026-12-21T01:57:22.541016+00:00", "delivered_ticket_sha256": "214a06d0e7b7ac217da0eb0deb03940639c90d781ff1cd9640dce861bbe8df82", "settled_ticket_sha256": "3e51a298276bf48563abc4ec6b6ef38800df5e2822146e6377e9f803d6c0e174"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 10, "TPI-L": 10, "SRI-L": 10, "T3I-L": 10, "HPI-L": 10}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 10, "second_pre_rank": 7, "third_pre_rank": 5, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 9, 6], "rescues": ["P2_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFIRMED |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 10, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4df4e9497b4fbd88`／Learning State `bef9ee31361c`</sub>
