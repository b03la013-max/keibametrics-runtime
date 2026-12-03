# 2026-12-03 OHI_11 詳細反省（自動・実購入なし）

- 公式着順：9-7-4-5-11（上位3頭 [9, 7, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 13；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 330／損益 -570／PFS 36.7%
- 参照：{"revision": "OHI_11.r2", "ticket_sha256": "83a3e50edae60dc499243668db493730c8f344a04cdc4274940338f131c58fdf", "frozen_at": "2026-12-03T19:25:10.284968+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1030／損益 -4970／PFS 17.2%
- 参照：{"final_receipt_sha256": "89bc45af636e597a89c7f4f773d39871e93a15b06daec943436b62894ec1d87a", "result_receipt_sha256": "a54d6fa63e94ee42184b985bbc43645c76440d8e3973fbdb808b43857127323c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e52cb23aa58e5c003eafae4311a78ba9d0868ba6f7c46dfc1383c63959b86acf", "signed_final_ticket_count": 168, "signed_final_total_investment": 16800, "signed_final_settlement": {"invest": 16800, "refund": 0, "effective_invest": 16800, "payout": 12100, "pfs": 72.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T11:01:11.777155+00:00", "source_receipt_sha256": "48600c809ad6d583e70748c4961f5b92a0a0e37b86d7f5c6a0821839086e7917", "signed_final_at": "2026-12-03T11:01:25.947967+00:00", "delivered_ticket_sha256": "725673d948402a9aeac868d00162f0ea03a6f6f4554aba2a189c960d830fa907", "settled_ticket_sha256": "89bc45af636e597a89c7f4f773d39871e93a15b06daec943436b62894ec1d87a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 3, "T3I-L": 6, "HPI-L": 8}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補8頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 7, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 17.2, "profit_loss": -4970, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 17.2, "tickets": 60, "payout": 1030} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4d2e3956f6de8f06`／Learning State `8131de6fec3c`</sub>
