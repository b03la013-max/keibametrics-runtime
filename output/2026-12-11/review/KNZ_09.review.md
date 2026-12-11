# 2026-12-11 KNZ_09 詳細反省（自動・実購入なし）

- 公式着順：8-3-2-11-10（上位3頭 [8, 3, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 9／2着 4／3着 3；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_09.r2", "ticket_sha256": "4f142cdc4110ad1d8ab75094fafc9dcb769966e5178e5a647df991b47d10bb45", "frozen_at": "2026-12-11T18:41:20.616091+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 14280／損益 11280／PFS 476.0%
- 参照：{"final_receipt_sha256": "b1a3a76b0074cc18853f172ac0b83c1d714f3b3fae77429f3b94b91b91a947df", "result_receipt_sha256": "b330faeced489325f06fba7d946a356dfcb3c2d8f6554cbbbe299bc780b30e4f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "42c111b4a5b6813d3a0a3712b00a56e7a2b517a634946450b8d10da1fa6ea6c2", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 14280, "pfs": 91.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T09:44:36.593349+00:00", "source_receipt_sha256": "7a999dc284970df75901f329e2c3df6be15ac41ce0746312c87049705ab9b896", "signed_final_at": "2026-12-11T09:44:49.788244+00:00", "delivered_ticket_sha256": "f0033497bdc4ef7fc11399df032eaf14fd691033bf85574e9abc564b2d51ac6e", "settled_ticket_sha256": "b1a3a76b0074cc18853f172ac0b83c1d714f3b3fae77429f3b94b91b91a947df"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 4, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 3, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 476.0, "profit_loss": 11280, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5c4606751da069e6`／Learning State `673320b47d38`</sub>
