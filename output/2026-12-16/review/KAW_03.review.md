# 2026-12-16 KAW_03 詳細反省（自動・実購入なし）

- 公式着順：3-6-4-2-5（上位3頭 [3, 6, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 280／損益 -420／PFS 40.0%
- 参照：{"revision": "KAW_03.r2", "ticket_sha256": "060f8cca3d0aad941db9e5f6915694dd9ef158b3849f442baf37aa73543ce999", "frozen_at": "2026-12-16T15:09:04.660017+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 840／損益 -2160／PFS 28.0%
- 参照：{"final_receipt_sha256": "1cc6f3b16c25723992fc54d5e912a4b6bea8761cd20cf9dc29c7c8f46670e4e8", "result_receipt_sha256": "2af18876efbcf6fc4e1028b41147177c14bb731438fa7685300c2a86c0ee8be3", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "cbbf42a59a63648480e9c28f448b473695d79752c3875944335b32911e16ce59", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 840, "pfs": 9.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T06:11:18.040796+00:00", "source_receipt_sha256": "bde511a37c463726bb014d481fb9026b09ae1a7e831a7c27e42c662f2564118e", "signed_final_at": "2026-12-16T06:11:29.661269+00:00", "delivered_ticket_sha256": "fe224b5c42482bf3390bdf11b6e783ea1bec4ce80389e3b9b59a531d7e44ea5f", "settled_ticket_sha256": "1cc6f3b16c25723992fc54d5e912a4b6bea8761cd20cf9dc29c7c8f46670e4e8"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 2, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 6, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 28.0, "profit_loss": -2160, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 28.0, "tickets": 30, "payout": 840} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cd1bf41398309d93`／Learning State `4fa7059ae883`</sub>
