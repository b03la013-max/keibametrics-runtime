# 2026-12-10 SON_02 詳細反省（自動・実購入なし）

- 公式着順：2-4-5-3-1（上位3頭 [2, 4, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 2／3着 4；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_02.r2", "ticket_sha256": "8b9da6922f2920d169ae6b341ef7e06e443488c7d1c51f1e8a5120f48052a669", "frozen_at": "2026-12-10T10:25:42.400259+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 4640／損益 1640／PFS 154.7%
- 参照：{"final_receipt_sha256": "4f8199d9ee4f652a24f96d99aa240fa0da049d4cbe6d71a6088521db1278283e", "result_receipt_sha256": "15e3469e070d644e615e78bb51fb81e5c9b58fdabe22eec13ad5b6fb9e7d52ef", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e7365291cb34ceda7ce46d9e01f5e4d77f05e5af54b9bd533ca5b4968a48626c", "signed_final_ticket_count": 75, "signed_final_total_investment": 7500, "signed_final_settlement": {"invest": 7500, "refund": 0, "effective_invest": 7500, "payout": 4640, "pfs": 61.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T01:27:11.944801+00:00", "source_receipt_sha256": "c70ef9b66922dcf9efcb5f6b7d9fced3d28eab50a4e3d36c995d8df09e711b88", "signed_final_at": "2026-12-10T01:27:21.309569+00:00", "delivered_ticket_sha256": "d0a3caf0153b11548792edcb8b44818d8b3b76e65f019ad288f203550d13ac40", "settled_ticket_sha256": "4f8199d9ee4f652a24f96d99aa240fa0da049d4cbe6d71a6088521db1278283e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 4, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 154.7, "profit_loss": 1640, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d23d9dded100a263`／Learning State `bdc54c02c393`</sub>
