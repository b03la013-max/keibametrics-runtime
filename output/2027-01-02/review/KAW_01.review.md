# 2027-01-02 KAW_01 詳細反省（自動・実購入なし）

- 公式着順：5-10-6-1-3（上位3頭 [5, 10, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 2／3着 8；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_01.r2", "ticket_sha256": "4be761cea69264e5c4b53b1a17d98adcc34b685d8a926e6861d1cec192f3a01f", "frozen_at": "2027-01-02T10:15:11.797559+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 920／損益 -5080／PFS 15.3%
- 参照：{"final_receipt_sha256": "ebddc39aba42694b6eb98ac88427a04f2a7c45f391dea4960e5b87bdd3a78dab", "result_receipt_sha256": "4032cc999663b58ca269f9be02ee1be82588748ac6448233db2f970113844853", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5ad03e35d38a3c2ce849c07481aaeb7312fb3712703f25db82832b8d098706ef", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 10780, "pfs": 81.7}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T01:18:39.798466+00:00", "source_receipt_sha256": "21d6da469eb69c1b27e3860a1f24d38504614d67fac4a789e15a80bfa801a109", "signed_final_at": "2027-01-02T01:18:53.023902+00:00", "delivered_ticket_sha256": "0bc4f22f4b3099a20158fe7918994bce1bc641d0754eebb61e46599ff2a50d5a", "settled_ticket_sha256": "ebddc39aba42694b6eb98ac88427a04f2a7c45f391dea4960e5b87bdd3a78dab", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 10, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 15.3, "profit_loss": -5080, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 15.3, "tickets": 60, "payout": 920} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5a1c7c3742ced5b1`／Learning State `f709e0c0609a`</sub>
