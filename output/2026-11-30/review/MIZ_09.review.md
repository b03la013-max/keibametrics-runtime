# 2026-11-30 MIZ_09 詳細反省（自動・実購入なし）

- 公式着順：9-2-3-11-7（上位3頭 [9, 2, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 10／3着 8；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_09.r2", "ticket_sha256": "ab0592a09dee253fc9a9fac8bec32eebb611c964f484c68c7ee8021a3a4736b5", "frozen_at": "2026-11-30T15:35:08.262110+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1090／損益 -4910／PFS 18.2%
- 参照：{"final_receipt_sha256": "166e13d46bcde5af2059656c9277b34ac30c5d8b8f4530ff628bb26c1dd37fdf", "result_receipt_sha256": "b4edb38da8f5fd078b3ab5956140fd44c05ff4915a75c5823677d50c95e62de7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "efb22c65b20c9b61b958bc9805a91e1a472239da196361b6fe986036e14f709d", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 5450, "pfs": 34.9}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T07:11:14.137280+00:00", "source_receipt_sha256": "333abb50533022450b3ecd9bf5e93ed154e999ee045cf7b69f8a2108b2d4eb74", "signed_final_at": "2026-11-30T07:11:26.698804+00:00", "delivered_ticket_sha256": "7cc29c42d3d6dd47991d6b3079513e9f6c0d637eef40122de5b13c5ddce95f8b", "settled_ticket_sha256": "166e13d46bcde5af2059656c9277b34ac30c5d8b8f4530ff628bb26c1dd37fdf"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（グレンノアラシ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 2, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 18.2, "profit_loss": -4910, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 18.2, "tickets": 60, "payout": 1090} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `750fee865e229769`／Learning State `9d30e2bd5ebc`</sub>
