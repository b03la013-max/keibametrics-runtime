# 2026-12-22 KNZ_12 詳細反省（自動・実購入なし）

- 公式着順：7-12-2-10-9（上位3頭 [7, 12, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 2／3着 9；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "KNZ_12.r2", "ticket_sha256": "fdf3107c03fb8a7ac07306167a7dcc47fc2fd8b92db191652b7c062d61640b5e", "frozen_at": "2026-12-22T18:07:07.738405+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2610／損益 -3390／PFS 43.5%
- 参照：{"final_receipt_sha256": "8b30e765745ee6bed34f92e61f1932b72239bf0042ad1fc07d6c8a6e89ca24b8", "result_receipt_sha256": "564aa8ad7402ef4fd4cbd51be4c0d52d0df4a382fe8fa9764e579f5e284ac799", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c031017bef9ac5818d26a61a1a3b1133c90a8d5b41bdd09f6c1311ae07e4c41b", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 24770, "pfs": 158.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T09:13:12.861090+00:00", "source_receipt_sha256": "9c7714ac5210b72e960cd0886a55b8a6f6263e90b06a9627b49e935c30e3abca", "signed_final_at": "2026-12-22T09:13:24.360250+00:00", "delivered_ticket_sha256": "8ad6dcf669d7153638f785ead56792f441faed7f0579957549a20a9dd77b5194", "settled_ticket_sha256": "8b30e765745ee6bed34f92e61f1932b72239bf0042ad1fc07d6c8a6e89ca24b8"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 5, "SRI-L": 3, "T3I-L": 3, "HPI-L": 7}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 12, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 43.5, "profit_loss": -3390, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 43.5, "tickets": 60, "payout": 2610} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5745e8454d9c895b`／Learning State `b38afbde564e`</sub>
