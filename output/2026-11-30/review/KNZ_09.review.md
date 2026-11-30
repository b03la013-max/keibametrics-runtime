# 2026-11-30 KNZ_09 詳細反省（自動・実購入なし）

- 公式着順：9-7-8-4-1（上位3頭 [9, 7, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 9；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_09.r2", "ticket_sha256": "6b9ddddb16be5a2b1512b2085869e1aa2a03a7af2109ef5e2daf4dac8a8aa674", "frozen_at": "2026-11-30T16:40:08.179182+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2060／損益 -3940／PFS 34.3%
- 参照：{"final_receipt_sha256": "82a8a5aa6e8b83bac2f8126df6ea810d9d31c039b7ba295a923f66afb98abd6c", "result_receipt_sha256": "d672d11c5632b5c7b58c8ceb43b50f331c15e36401ee55e3b65f671bc876d5b3", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6d1b5ecba1407308631c909316d063a62f139fdfc65861ea417dc94c7cf3a13b", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 8180, "pfs": 62.0}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T08:17:50.154682+00:00", "source_receipt_sha256": "0e2ce4a4806f3a279a9a9261f076dd98e75fe43ea2a9d3730b92ad5a3024e411", "signed_final_at": "2026-11-30T08:18:01.803058+00:00", "delivered_ticket_sha256": "32c125b3821a4846dbee35ba275c7d816bb4aef3cb915524483bdf48689f7561", "settled_ticket_sha256": "82a8a5aa6e8b83bac2f8126df6ea810d9d31c039b7ba295a923f66afb98abd6c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 34.3, "profit_loss": -3940, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 34.3, "tickets": 60, "payout": 2060} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cbbf8ff8926a29e9`／Learning State `ca9598c607bd`</sub>
