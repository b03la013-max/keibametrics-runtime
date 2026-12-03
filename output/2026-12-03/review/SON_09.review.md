# 2026-12-03 SON_09 詳細反省（自動・実購入なし）

- 公式着順：5-1-10-3-8（上位3頭 [5, 1, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1610／損益 910／PFS 230.0%
- 参照：{"revision": "SON_09.r2", "ticket_sha256": "79474b93c1c50a73cbbfd477f4cae4f891589df5a816fc8cd77375971c41e44d", "frozen_at": "2026-12-03T14:00:04.865912+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 360／損益 -5640／PFS 6.0%
- 参照：{"final_receipt_sha256": "a4c19d657ebc7ff89a3fa1f37b8b5ec8eff5c355114de72f580f2392d7cec55f", "result_receipt_sha256": "305a6ab04ba3bb7a3ee69b165a664db5610f0bea3f171889a44630d44e6239d8", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5a4a3d03ddeedce14d31309a79271855129cfc3e85217a08d8deec46a7211fc9", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3610, "pfs": 27.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T05:37:13.653460+00:00", "source_receipt_sha256": "153fcede5a88410aad2a18b6889a2c03d3a6184583d59b94a818cebc9ba5b6ea", "signed_final_at": "2026-12-03T05:37:25.681390+00:00", "delivered_ticket_sha256": "ea966614f6e5066bfa15313c353fbdc7976ea45f5a0655c62680d0ae6afbb723", "settled_ticket_sha256": "a4c19d657ebc7ff89a3fa1f37b8b5ec8eff5c355114de72f580f2392d7cec55f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 3, "T3I-L": 6, "HPI-L": 4}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 1, 10], "rescues": [], "supports": ["P2_ROLE_CONFIRMED"], "misses": [ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 6.0, "profit_loss": -5640, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 6.0, "tickets": 60, "payout": 360} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8cb48929e25d4c6a`／Learning State `7bb64882db4a`</sub>
