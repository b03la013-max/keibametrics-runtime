# 2026-12-11 KNZ_11 詳細反省（自動・実購入なし）

- 公式着順：9-5-4-6-7（上位3頭 [9, 5, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 540／損益 -160／PFS 77.1%
- 参照：{"revision": "KNZ_11.r2", "ticket_sha256": "0c5c47000dfd236143be383ccfe67e71bdf8a4f529ea7e75f11855d0887fed26", "frozen_at": "2026-12-11T19:51:30.039987+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1790／損益 -1210／PFS 59.7%
- 参照：{"final_receipt_sha256": "1c1d88cf3acaea4fa0726cb94fd9cf5a5016309b5214dc4d234d4254677bf35f", "result_receipt_sha256": "7df05ccf5335bfb8fce71dade69c534d1b2d2c1835944aa0320eec7ba7dde591", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "73f3b6dfe58ea768925fe1d6bb1379b2b6a6d48012b61d9a27afea92838304c2", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 1790, "pfs": 12.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T10:53:46.945131+00:00", "source_receipt_sha256": "efa42fb3495c04b379fe7217a2a0f62ebdf1db72bedbef556f1c72ebd92b08fa", "signed_final_at": "2026-12-11T10:54:00.454356+00:00", "delivered_ticket_sha256": "9191e713a4167cf75090c305faf34b4e01398c8a29e544fccf02819b7ea3b52e", "settled_ticket_sha256": "1c1d88cf3acaea4fa0726cb94fd9cf5a5016309b5214dc4d234d4254677bf35f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 5, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 59.7, "profit_loss": -1210, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 59.7, "tickets": 30, "payout": 1790} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5fae95549f586873`／Learning State `4a9b6529fbe5`</sub>
