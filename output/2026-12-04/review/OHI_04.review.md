# 2026-12-04 OHI_04 詳細反省（自動・実購入なし）

- 公式着順：6-5-2-4-1（上位3頭 [6, 5, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 5／2着 7／3着 4；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_04.r2", "ticket_sha256": "e0a08af671c66faccb15a0849c1a0610f6051859cd7a2a6c78a4957fe782e6f0", "frozen_at": "2026-12-04T15:23:05.687858+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 6／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 36800／損益 30800／PFS 613.3%
- 参照：{"final_receipt_sha256": "21d8cb91c886cd8e55299eaee78bcb16ac5f290fb6bc4c4891f429f2b099d877", "result_receipt_sha256": "573aaaa9bef1af21e020aca7a18cbc3a83363a2ecd73b980ca46307907ef8a91", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7d8041e1f8e4662ab2465abcb54e347ce69a02cc09fe3c9b875f93d3c3aa8cf5", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 241490, "pfs": 2683.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T06:59:50.623923+00:00", "source_receipt_sha256": "4ad1d4d35d732e33c152f0d2d2924db87b122cdfea09c458b6737592212edcbf", "signed_final_at": "2026-12-04T07:00:00.311795+00:00", "delivered_ticket_sha256": "68bc83c5f5a1b31d80b21da8343dd4accb1f2b9eb9d21d3f6de37eb7ea4af284", "settled_ticket_sha256": "21d8cb91c886cd8e55299eaee78bcb16ac5f290fb6bc4c4891f429f2b099d877"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 7, "T3I-L": 6, "HPI-L": 2}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ツキノワルツ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 6, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 2], "rescues": [], "supports": ["P3_ROLE_CONFIRMED", "ORDERED_PAIR |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | OK | {"pfs": 613.3, "profit_loss": 30800, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `9daa62981ecbcb90`／Learning State `722ab5a630ca`</sub>
