# 2026-12-13 KNZ_05 詳細反省（自動・実購入なし）

- 公式着順：1-9-8-5-7（上位3頭 [1, 9, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 8／3着 6；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 300／損益 -400／PFS 42.9%
- 参照：{"revision": "KNZ_05.r2", "ticket_sha256": "da38347d684b81cc9862083975b29ca5fdd165cb31b1d14d246587426bc2634f", "frozen_at": "2026-12-13T15:52:04.187035+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 4470／損益 1470／PFS 149.0%
- 参照：{"final_receipt_sha256": "dd29988213016d6e3a7114ad38946fd1a740875457fa7387d336c6bd75d06550", "result_receipt_sha256": "53247018abbbc5d2cba52fcdf1c5f234043cfa00c58dd0f2a241582a65275f19", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8e821ca8298b9311663b4926b8d6137c5e92c02e5440fa9c29219ba9fe0d8b43", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 4470, "pfs": 37.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T07:00:55.040995+00:00", "source_receipt_sha256": "1ccdfbdedc0e19236cbaa7accde60a8e88020aff3404c9d803d8e5eaa63f5f73", "signed_final_at": "2026-12-13T07:01:05.255079+00:00", "delivered_ticket_sha256": "629f872b1da271b9996f9620650b4406f0b826100a415994672bb5e1f45c00f0", "settled_ticket_sha256": "dd29988213016d6e3a7114ad38946fd1a740875457fa7387d336c6bd75d06550"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ワカムシャ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 9, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 149.0, "profit_loss": 1470, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `45eb3258b9b54d88`／Learning State `b9432c6e7ffb`</sub>
