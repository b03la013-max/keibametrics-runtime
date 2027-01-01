# 2027-01-01 KOC_09 詳細反省（自動・実購入なし）

- 公式着順：6-2-7-5-1（上位3頭 [6, 2, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 4／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_09.r2", "ticket_sha256": "10bfbb635f4286a69998586cf2500ca117c846086a9e98bb1c6b40ff46446b43", "frozen_at": "2027-01-01T16:37:18.895753+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 15380／損益 9380／PFS 256.3%
- 参照：{"final_receipt_sha256": "7463f489ff3152b9cef2c37ea99db0b25d5031248d760f6c439bafec9f919e69", "result_receipt_sha256": "aa270e46750b8767b45bac3ef18631c8693b17c75ef0a0b58b7e998e0a52d5e1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "881f025d3259c39e4a18582b95c6011f80d369cd6690893e91a5d6e0abf4f764", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 15380, "pfs": 128.2}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T07:39:22.272151+00:00", "source_receipt_sha256": "8d40b25bd2cb1c1a64d6d90ae83827699d870a8051dfcc1a98182d213a66e502", "signed_final_at": "2027-01-01T07:39:29.853627+00:00", "delivered_ticket_sha256": "de0cee1f5b01e119e77fcc98b53dc29ea48cdac6aa8608224917c88d84d15770", "settled_ticket_sha256": "7463f489ff3152b9cef2c37ea99db0b25d5031248d760f6c439bafec9f919e69", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [9]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 2, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 256.3, "profit_loss": 9380, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `47b1e4dce0b0cc39`／Learning State `ecce6e2b16de`</sub>
