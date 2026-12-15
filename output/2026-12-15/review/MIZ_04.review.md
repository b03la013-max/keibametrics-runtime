# 2026-12-15 MIZ_04 詳細反省（自動・実購入なし）

- 公式着順：4-5-3-7-9（上位3頭 [4, 5, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_04.r2", "ticket_sha256": "f1c2097c3dd1da0b2ff593b570cf38c9fc1c71f73bf6f726fee8b0273d1678b7", "frozen_at": "2026-12-15T11:32:27.597526+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1170／損益 -1830／PFS 39.0%
- 参照：{"final_receipt_sha256": "6b3848a129e4911e59eda230c93611d2d5ba13b233de35a22ae10de20895f0c2", "result_receipt_sha256": "ed4ab7811dbc12f4ed9e930608fa497a35c4e8fa6d5cb6135235dc5b222263c2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a07bb5627adc89c1793094657b20b6875a1b93dc6fad7f5da263cbcac7535bb4", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 16780, "pfs": 116.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T02:35:47.782167+00:00", "source_receipt_sha256": "d1a657c652d8762c92beb252dd6cf02eb925999984a48febb06ec4a896bbef89", "signed_final_at": "2026-12-15T02:36:01.422268+00:00", "delivered_ticket_sha256": "0b7bb1c2704aca9259429016edb5a850c92dad448b2ecbe7522b5c780bc9cbb4", "settled_ticket_sha256": "6b3848a129e4911e59eda230c93611d2d5ba13b233de35a22ae10de20895f0c2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [10]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（リアルナイスガール）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 5, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 39.0, "profit_loss": -1830, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 39.0, "tickets": 30, "payout": 1170} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `89789c9c63e3659e`／Learning State `602f1a75e081`</sub>
