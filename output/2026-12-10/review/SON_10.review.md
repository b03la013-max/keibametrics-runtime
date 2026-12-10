# 2026-12-10 SON_10 詳細反省（自動・実購入なし）

- 公式着順：3-9-8-4-6（上位3頭 [3, 9, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 760／損益 60／PFS 108.6%
- 参照：{"revision": "SON_10.r2", "ticket_sha256": "709146439ce668311c32949e4b225b0b3a0cf9cbc4d9748a8449b826e4c5a4ff", "frozen_at": "2026-12-10T14:46:30.081439+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 410／損益 -2590／PFS 13.7%
- 参照：{"final_receipt_sha256": "d6de8a8e2d1f627a5a5e39472938bb7de34c856a66368fe7380432b95e7ab3ff", "result_receipt_sha256": "ef78aa751888a731842b833b27c13f0d23343a5c346bdc57d57cd71e2f31f785", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6bced22b376b4b32b1175925d62a1ba629f783364efd6f5211eead164f367f16", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2210, "pfs": 16.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T05:48:47.194737+00:00", "source_receipt_sha256": "004356f736ef328cea7d275c584c74c483c599b570c40e9d20d39970af48f7ad", "signed_final_at": "2026-12-10T05:48:59.060599+00:00", "delivered_ticket_sha256": "ed3b33782e03469e897381f968b658a8577ca86c25263322df997659cd5726f4", "settled_ticket_sha256": "d6de8a8e2d1f627a5a5e39472938bb7de34c856a66368fe7380432b95e7ab3ff"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ララヴァニーユ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 9, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 13.7, "profit_loss": -2590, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.7, "tickets": 30, "payout": 410} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9912600645f6eb6f`／Learning State `c3185d8b6b75`</sub>
