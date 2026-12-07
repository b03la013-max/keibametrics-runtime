# 2026-12-07 MIZ_09 詳細反省（自動・実購入なし）

- 公式着順：6-11-9-5-2（上位3頭 [6, 11, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 870／損益 170／PFS 124.3%
- 参照：{"revision": "MIZ_09.r2", "ticket_sha256": "9f3b87a1c2c9ac330e2dc67923bedf132776a8e35eb8bb2da369c93e821fa686", "frozen_at": "2026-12-07T14:36:34.117747+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 7460／損益 1460／PFS 124.3%
- 参照：{"final_receipt_sha256": "f0f3c46c1d616da55757fdf43de2c64a62efeb18335ec3e1e4979f75541731e9", "result_receipt_sha256": "98c8e0e348b827aade470e707866b0866038c6e83b55505e5cac1a8508429bd5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e03aeec3e9cdbad24fc40e9c541e33260199f9f8388f146df9f825008d2439bd", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 7460, "pfs": 47.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T05:39:41.269744+00:00", "source_receipt_sha256": "e41164857a051f95ea06ce2ed33ef8098a3ef7a93173c41d7b62e4751a5ada45", "signed_final_at": "2026-12-07T05:39:55.191329+00:00", "delivered_ticket_sha256": "c58ac314f6158c93afafb6e1d9dbedd8172bf56e274ebfdf25af94d86091829e", "settled_ticket_sha256": "f0f3c46c1d616da55757fdf43de2c64a62efeb18335ec3e1e4979f75541731e9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（アイノヴァルキリー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 11, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 124.3, "profit_loss": 1460, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f4fccf2bed334605`／Learning State `ccf871c26cd9`</sub>
