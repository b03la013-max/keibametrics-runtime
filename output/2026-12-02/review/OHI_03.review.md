# 2026-12-02 OHI_03 詳細反省（自動・実購入なし）

- 公式着順：8-7-1-6-3（上位3頭 [8, 7, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 4／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1580／損益 880／PFS 225.7%
- 参照：{"revision": "OHI_03.r2", "ticket_sha256": "57eaa2152d334a566eee36629c2ee07f2ad6afd9154412cb8f2c8da01c8d6a77", "frozen_at": "2026-12-02T14:50:02.194449+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 3／3着 1；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5460／損益 -540／PFS 91.0%
- 参照：{"final_receipt_sha256": "31071ab4c76196ae2927be4b338e48c5f5f4aa3c700acbaecf9c9b9765df8e42", "result_receipt_sha256": "dfbec5c899c498ee97c8da18e7aadb83a913ec9856f67387f8176ae8cd308ccf", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b363d6ed3ec6a6a4b6153ba0d5a72d04f8119b698631c73687c9bac9c031749e", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-02T06:26:18.455476+00:00", "source_receipt_sha256": "f35b0b9ad5fccb46b045970012d1549ecc554d4e4d5a87855db945009e5939d5", "signed_final_at": "2026-12-02T06:26:29.180453+00:00", "delivered_ticket_sha256": "34404a05baf64012c52f8483c9707058c8dc5c14af2eb948a9a704720dd5d1a4", "settled_ticket_sha256": "31071ab4c76196ae2927be4b338e48c5f5f4aa3c700acbaecf9c9b9765df8e42"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ディアローラ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 7, 1], "rescues": ["WINNER_ROLE_RESCUE", "ORDERED_PAIR_RESCUE", "PAIR |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 91.0, "profit_loss": -540, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 91.0, "tickets": 60, "payout": 5460} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `32d88403e1e8a1e0`／Learning State `9dda144bd247`</sub>
