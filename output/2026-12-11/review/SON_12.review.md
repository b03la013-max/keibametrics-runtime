# 2026-12-11 SON_12 詳細反省（自動・実購入なし）

- 公式着順：9-8-3-4-2（上位3頭 [9, 8, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 900／返還 0／払戻 1320／損益 420／PFS 146.7%
- 参照：{"revision": "SON_12.r2", "ticket_sha256": "85eb349f50caa74c79c882ad4c759b684eb67ac1b3fa4ccb4a582dc803c57115", "frozen_at": "2026-12-11T15:57:18.349811+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 8220／損益 5220／PFS 274.0%
- 参照：{"final_receipt_sha256": "2f2aa29714391f2ffd6bb76fbe09bddc635db56ce1a8194d4a73ff79dcc0bf6b", "result_receipt_sha256": "212fd265f363a22bcaed1438907e768b31d7bb41e9fb37f660e129423958a3fa", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "35155029555fb4a524270d3c2dfabe5594a383f843176691968bfebd4dc581cf", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 8220, "pfs": 62.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T06:58:51.902194+00:00", "source_receipt_sha256": "f4a5cb37186650f848f27cedba0c19ca6c89c10bcd5b574000645c6ae6b4f4b3", "signed_final_at": "2026-12-11T06:59:03.572397+00:00", "delivered_ticket_sha256": "232d5e3f0a2092d6a5aa88960ec0fbfead3876706a63bf91db972b8f23f71db3", "settled_ticket_sha256": "2f2aa29714391f2ffd6bb76fbe09bddc635db56ce1a8194d4a73ff79dcc0bf6b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補6頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 8, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 274.0, "profit_loss": 5220, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `df839967c58c5b8f`／Learning State `b7bd18b732e1`</sub>
