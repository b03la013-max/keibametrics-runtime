# 2026-11-30 KNZ_04 詳細反省（自動・実購入なし）

- 公式着順：2-1-6-4-5（上位3頭 [2, 1, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1210／損益 510／PFS 172.9%
- 参照：{"revision": "KNZ_04.r2", "ticket_sha256": "1431622ada6ed5ee1f78a2cce470f5564a443efbb41ee046fbb664eceebe4767", "frozen_at": "2026-11-30T13:45:05.268190+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 12320／損益 6320／PFS 205.3%
- 参照：{"final_receipt_sha256": "f55af3cdd9a635246e813851c661d9c34a6ac9515ac87cd9f30688b72a91fadc", "result_receipt_sha256": "b868fd4888eda17a3b0df9e78303c1557c67b1017b71d9497e28be7f811ff734", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "def7b476d95293a694621a781046986288235c0177b2a5eacd8f878f85b93e08", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 12320, "pfs": 136.9}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T05:22:16.965846+00:00", "source_receipt_sha256": "46cfa209935440484fc18770c25ad3bb9cfc2a5ea814edddbc71f6c2ccfe345e", "signed_final_at": "2026-11-30T05:22:26.652722+00:00", "delivered_ticket_sha256": "d62ead1103c837f9bc978719d97c7f6fe0fa7fc9272e4fac4cdbd83a120024af", "settled_ticket_sha256": "f55af3cdd9a635246e813851c661d9c34a6ac9515ac87cd9f30688b72a91fadc"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ダイユウアドバンス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 1, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 205.3, "profit_loss": 6320, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7ae6347f77fc6181`／Learning State `17a4307b99e5`</sub>
