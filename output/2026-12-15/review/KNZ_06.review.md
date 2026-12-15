# 2026-12-15 KNZ_06 詳細反省（自動・実購入なし）

- 公式着順：4-2-7-5-1（上位3頭 [4, 2, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 640／損益 -60／PFS 91.4%
- 参照：{"revision": "KNZ_06.r2", "ticket_sha256": "36aa01aa07c368daafd05893391dc750da4880c5b02945986a0c11e0fe94f8c7", "frozen_at": "2026-12-15T16:42:24.481364+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1790／損益 -1210／PFS 59.7%
- 参照：{"final_receipt_sha256": "2ce510f5d7cda88384a5ec1986533a4ce967d7344bb0343015fc2bb4ca058e8f", "result_receipt_sha256": "b490696d7c3c6ac9edabbe070dd5963d0f7e53c2cded2e4e76b8083a4de839b8", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2d93a866b77632c8d9da986e930613f563c64d1e454401f905915aa940ef7b40", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1790, "pfs": 19.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T07:44:33.949278+00:00", "source_receipt_sha256": "45a96fe792a14556d71d8da4d8fb349026b586133b3449189db1f562059a56ab", "signed_final_at": "2026-12-15T07:44:44.950443+00:00", "delivered_ticket_sha256": "c9bcab8fdf9d06914d2e0d0d4da75d4050bb5ad8b39c7519a9c65def09e82f63", "settled_ticket_sha256": "2ce510f5d7cda88384a5ec1986533a4ce967d7344bb0343015fc2bb4ca058e8f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.074} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 2, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 59.7, "profit_loss": -1210, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 59.7, "tickets": 30, "payout": 1790} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7c69a5241184d26a`／Learning State `056dbc1e565b`</sub>
