# 2026-12-15 KAW_03 詳細反省（自動・実購入なし）

- 公式着順：2-4-6-3-5（上位3頭 [2, 4, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 110／損益 -590／PFS 15.7%
- 参照：{"revision": "KAW_03.r2", "ticket_sha256": "678be2b2006b8135410625c18ae47c1b5d8982c162c6d159672d70139fc5bb8b", "frozen_at": "2026-12-15T15:22:23.324594+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1480／損益 -1520／PFS 49.3%
- 参照：{"final_receipt_sha256": "8ef71c8981389d5531e0cc9d914de1528de8e4efca42ed37db90457430ad8de4", "result_receipt_sha256": "ed611c49fc8cab4fe23399adac855e53e4d9f11a9926dde6bc41f9dc39a86b72", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "55443db37bb993f36ce16f11465613cd812f5a1b69047670a93938299a24a7ad", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 1480, "pfs": 14.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-15T06:51:39.704873+00:00", "source_receipt_sha256": "1264859b2dd5534c208b9cc4119eeb8f19eb5b9964d657583bd009f6e253c080", "signed_final_at": "2026-12-15T06:51:48.644106+00:00", "delivered_ticket_sha256": "3522ecca984931b6a0983531cab915818ca573dcbe8e7614e96af136794fd108", "settled_ticket_sha256": "8ef71c8981389d5531e0cc9d914de1528de8e4efca42ed37db90457430ad8de4"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 4, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 49.3, "profit_loss": -1520, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 49.3, "tickets": 30, "payout": 1480} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f16e2ff29b99d74f`／Learning State `f5d733de3aa4`</sub>
