# 2026-12-01 KNZ_11 詳細反省（自動・実購入なし）

- 公式着順：3-2-5-4-1（上位3頭 [3, 2, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 0／払戻 460／損益 -340／PFS 57.5%
- 参照：{"revision": "KNZ_11.r2", "ticket_sha256": "690366c0b19da809b74628d6da3d066adbaa1a031216211dbfc9ff722f487cf8", "frozen_at": "2026-12-01T19:15:12.164153+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 1／3着 4；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1590／損益 -4410／PFS 26.5%
- 参照：{"final_receipt_sha256": "4c961663a56fc0d131b6ddc4c51117a35b512ea6ff8b3066b7c755b9269b7660", "result_receipt_sha256": "8fc7a846cae3e48c68a47d03b9d5330ed72b0f0e15f3a505ca00e00bb0a532d2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "601e6ca354b4492725a44448c7ae52e6dc709abcbd68f5e5f9aa864edfd53f65", "signed_final_ticket_count": 48, "signed_final_total_investment": 4800, "signed_final_settlement": {"invest": 4800, "refund": 0, "effective_invest": 4800, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T10:51:08.646224+00:00", "source_receipt_sha256": "75986bcde41a713f5e96a4073baec4ce2ddb1fd89103ccee704b2e65de0c7759", "signed_final_at": "2026-12-01T10:51:17.761393+00:00", "delivered_ticket_sha256": "0eb80ba32eea8e84070f27e65e0a9e1fd60a2cd4cf58e4f00f8c2c37638a8ae4", "settled_ticket_sha256": "4c961663a56fc0d131b6ddc4c51117a35b512ea6ff8b3066b7c755b9269b7660"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 4, "SRI-L": 5, "T3I-L": 5, "HPI-L": 5}, "ruled_neutral_share": 0.076} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ハクサンパイオニア）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 5], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 26.5, "profit_loss": -4410, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 26.5, "tickets": 60, "payout": 1590} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ae21b076729f4958`／Learning State `2a3e63735849`</sub>
