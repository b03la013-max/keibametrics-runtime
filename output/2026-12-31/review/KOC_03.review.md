# 2026-12-31 KOC_03 詳細反省（自動・実購入なし）

- 公式着順：4-5-2-1-9（上位3頭 [4, 5, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 8；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_03.r2", "ticket_sha256": "526aa6ddce724bbfc7b72f6a005a0e398076f5d2410ae8a75f2e62f8e1f33452", "frozen_at": "2026-12-31T14:07:08.181453+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 350／損益 -5650／PFS 5.8%
- 参照：{"final_receipt_sha256": "73ad364d939c10b8d5e4cf95a138877731600905a26077082d401baf050859e6", "result_receipt_sha256": "7d19d0d978777d2c22e1279d3d67eebbef47cca177937c64a0b41e6200ef3bc3", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5087d99032dc684772befb87c6829535f94fa4dc5defef9f515c98d6a673c233", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 12480, "pfs": 94.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T05:10:12.590596+00:00", "source_receipt_sha256": "c8e7000a7766c97d03f2d9582dbdcefc58658123fd36e7f7ffa4ecc8f211d1d8", "signed_final_at": "2026-12-31T05:10:20.651493+00:00", "delivered_ticket_sha256": "ec192f71d0cb473d79e5c58d6ebfb0b185a1d8473a5bd911f8d3a6abe201a4b1", "settled_ticket_sha256": "73ad364d939c10b8d5e4cf95a138877731600905a26077082d401baf050859e6", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 3, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 5, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 5.8, "profit_loss": -5650, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 5.8, "tickets": 60, "payout": 350} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `203f35f0ec465165`／Learning State `61dab3a02bac`</sub>
