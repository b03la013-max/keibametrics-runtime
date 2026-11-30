# 2026-11-30 MIZ_03 詳細反省（自動・実購入なし）

- 公式着順：2-10-3-1-8（上位3頭 [2, 10, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 3／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_03.r2", "ticket_sha256": "616b5e628b1e5c92a68b8d2b6ac1047d38b2fcba2236d90253303fb32b3b47da", "frozen_at": "2026-11-30T12:15:06.741303+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 99160／損益 93160／PFS 1652.7%
- 参照：{"final_receipt_sha256": "a92b3c5429f8793360d939c120bea0ab7258c2ee15c329d0c17b44b8c59c0339", "result_receipt_sha256": "e34c73802dc315f921a7bb12c488a5e42ea613be97a9fe479b293b818f7043ce", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9a07ccedf498e433434cd6b961a0cdfc84080fa0c998b1b7ba6b5b841cadacfc", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 99160, "pfs": 751.2}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T03:50:04.967054+00:00", "source_receipt_sha256": "639b67dd63855bd8868d47d244b559f0a1f705c9f5429158e68479b0b752bd68", "signed_final_at": "2026-11-30T03:50:16.291608+00:00", "delivered_ticket_sha256": "c08864372d284c1b7e898ad4c0ad184fe663b484b30a460ae98dd6cd1f3c825c", "settled_ticket_sha256": "a92b3c5429f8793360d939c120bea0ab7258c2ee15c329d0c17b44b8c59c0339"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 3, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（エサン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 10, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 1652.7, "profit_loss": 93160, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ba584c40b6ff8ea1`／Learning State `b0f5abfc77d8`</sub>
