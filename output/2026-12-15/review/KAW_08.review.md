# 2026-12-15 KAW_08 詳細反省（自動・実購入なし）

- 公式着順：10-3-9-2-4（上位3頭 [10, 3, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 7；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_08.r2", "ticket_sha256": "3014a45461617d36e3631097482c0f3c213bdb1e26f40733e0b4079a415361fe", "frozen_at": "2026-12-15T17:52:25.271473+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 9890／損益 6890／PFS 329.7%
- 参照：{"final_receipt_sha256": "010cbeb301824e50b2db9b091b16bb8edbaf34b5266d7b2ac3354c2876ad5943", "result_receipt_sha256": "b55f5d2a88e0c9e08842d2c614fa732843faa5e3249b811171af6835781460f2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "da61e52fd8b84cec537d162e688fc00cf1347e4e72f4f2ce154ed3ac3099a10c", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 9890, "pfs": 63.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T08:55:50.431415+00:00", "source_receipt_sha256": "453bc1d34fd4be03aea5a28a4f95d8cf75b3b4dda27d130a49bdf7535b4a9981", "signed_final_at": "2026-12-15T08:56:04.476851+00:00", "delivered_ticket_sha256": "27756e362f38d2e85bdbfebf0171c9076baa801b6e4ff22c8cbdf5f8d39bcb71", "settled_ticket_sha256": "010cbeb301824e50b2db9b091b16bb8edbaf34b5266d7b2ac3354c2876ad5943"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 3, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 329.7, "profit_loss": 6890, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3255d911bb733f22`／Learning State `e6e13aba20b8`</sub>
