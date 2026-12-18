# 2026-12-18 KSM_10 詳細反省（自動・実購入なし）

- 公式着順：6-4-2-5-3（上位3頭 [6, 4, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 4720／損益 4020／PFS 674.3%
- 参照：{"revision": "KSM_10.r2", "ticket_sha256": "7e86e0e41e964c298b6627c4f036b86aaa94838c5f27387a1ba95df90749f07d", "frozen_at": "2026-12-18T14:20:38.999297+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 37460／損益 31460／PFS 624.3%
- 参照：{"final_receipt_sha256": "ed969c34eaa05e2e9c0a39a51169e3d643726d130e3711cf9200b1cf74698ba9", "result_receipt_sha256": "7cc91dbdaacb60f765a9eb91cc2fe74d798a6b07f2af2e4316e0b024f45cb52e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f4d6b0aefdced058663f1b1f5198d3aaaf9388aaba5089a541d408cbc1b54a04", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 37460, "pfs": 356.8}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T05:50:52.453335+00:00", "source_receipt_sha256": "de4ae19b7f4fdb1794fbc87f5c8e73bf1f6eb3e35e11667375c94424d593aa60", "signed_final_at": "2026-12-18T05:51:00.898992+00:00", "delivered_ticket_sha256": "fa70f5c872ec2519de3767ddfcd4870ea852d89b8260a454de6c4cfe150ddac3", "settled_ticket_sha256": "ed969c34eaa05e2e9c0a39a51169e3d643726d130e3711cf9200b1cf74698ba9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 4, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 4, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 624.3, "profit_loss": 31460, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f33abb7a0920bab1`／Learning State `239b01fefed1`</sub>
