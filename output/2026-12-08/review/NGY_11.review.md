# 2026-12-08 NGY_11 詳細反省（自動・実購入なし）

- 公式着順：3-7-1-10-5（上位3頭 [3, 7, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 0／払戻 1680／損益 880／PFS 210.0%
- 参照：{"revision": "NGY_11.r2", "ticket_sha256": "6a4fbca0d5984466b26fd613c2772efc730b9e058f1d2c57c408b997f99b9896", "frozen_at": "2026-12-08T19:05:16.196213+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5030／損益 -970／PFS 83.8%
- 参照：{"final_receipt_sha256": "03bca6e8e3e7741dcd7d4726b6b75a7e3626b7307f5e87328b96c647752b0aa9", "result_receipt_sha256": "acf8f53a5e19741bae7c5c2cd92a9d0f383fcddcf7995f572fec18d3ceb7a59b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1a0fd8b9af8fc1041f225b5fd44fd94c3115670d7bd5091112fe4168f42773c3", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 5030, "pfs": 34.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T10:08:24.282499+00:00", "source_receipt_sha256": "23b3a5e9bea4c14ffa90e3a8d40c58114cdd83758a215e8b0f0be3cd2efd0074", "signed_final_at": "2026-12-08T10:08:36.865518+00:00", "delivered_ticket_sha256": "6ff4673ca5b490c9a1cbc58c52aa20dedf8f46e0bb2fdb82dc8541b8db820cf4", "settled_ticket_sha256": "03bca6e8e3e7741dcd7d4726b6b75a7e3626b7307f5e87328b96c647752b0aa9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 5, "SRI-L": 4, "T3I-L": 1, "HPI-L": 5}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 7, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 83.8, "profit_loss": -970, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 83.8, "tickets": 60, "payout": 5030} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9d3b8c390f3e9a7e`／Learning State `78824a0f5f9d`</sub>
