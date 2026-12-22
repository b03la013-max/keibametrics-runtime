# 2026-12-22 KNZ_04 詳細反省（自動・実購入なし）

- 公式着順：10-9-4-7-8（上位3頭 [10, 9, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 310／損益 -1290／PFS 19.4%
- 参照：{"revision": "KNZ_04.r2", "ticket_sha256": "c3c1a56f389141553ec9a573c5889c6cfa4d1c44f57f33ceb76eb725dade8b9c", "frozen_at": "2026-12-22T13:28:22.793128+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6150／損益 150／PFS 102.5%
- 参照：{"final_receipt_sha256": "43e1b783e9388af4432b01177b27aef196fd36aab1d9f1fe3bfe6338651caad9", "result_receipt_sha256": "9e9786efa3a0636e37f9cedca5716e4555524d596ddfb87dfc116c34ce0eaa96", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "cc919edbfd123acd80f9f5829cbc2a7df154808ee9abc4b9b42173910313f8d1", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 6150, "pfs": 46.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T04:33:40.490273+00:00", "source_receipt_sha256": "221adb6fa0ec5c4947c61d01c1595854a225810e384cae32da6b7ba5f5c5995e", "signed_final_at": "2026-12-22T04:33:50.487788+00:00", "delivered_ticket_sha256": "e36c12bafea415d30bf98417a42dbe2c65adb308989c4e56275d730ba11cfd13", "settled_ticket_sha256": "43e1b783e9388af4432b01177b27aef196fd36aab1d9f1fe3bfe6338651caad9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ロックフラワー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 9, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 102.5, "profit_loss": 150, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `124a4b91da3a9a5b`／Learning State `7796e50aec9f`</sub>
