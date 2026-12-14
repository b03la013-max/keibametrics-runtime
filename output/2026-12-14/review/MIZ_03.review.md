# 2026-12-14 MIZ_03 詳細反省（自動・実購入なし）

- 公式着順：9-8-1-7-3（上位3頭 [9, 8, 1]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 3170／損益 1570／PFS 198.1%
- 参照：{"revision": "MIZ_03.r2", "ticket_sha256": "8f4af24c01048e4a01d9bdeee603dc84a5bb1b42e8453135b01b6aab5d0c94b3", "frozen_at": "2026-12-14T10:56:23.290261+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 11／3着 1；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "3d2ee6e8d67d43127f0f28246e918f2d9e1fe519ab7825a453e1725233ee1a97", "result_receipt_sha256": "a62c138c68c4c3f52f4eacf2e44bf685de27be50c90fdde89ff2b1bbbc0151f1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ccbf09323d2a719f57a1be97ba1d4e1f02a4b39f5948643fd6a9cc258a516b49", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 580, "pfs": 4.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T01:59:42.771989+00:00", "source_receipt_sha256": "fc196ab1724d46b537735e92ad86db88df47cf3d4851ae43f31cbe5942da8732", "signed_final_at": "2026-12-14T01:59:55.566537+00:00", "delivered_ticket_sha256": "ea97fcdf1713055b6da90c37b48e00c4e48a97c29f3de3e635654245deeea395", "settled_ticket_sha256": "3d2ee6e8d67d43127f0f28246e918f2d9e1fe519ab7825a453e1725233ee1a97"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.075} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ピースラッキー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 3, "second_pre_rank": 11, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 8, 1], "rescues": ["P2_ROLE_RESCUE", "ORDERED_PAIR_RESCUE", "PAIR_THI |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 11} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `db95b03d908fedf5`／Learning State `ed6e20f9cf92`</sub>
