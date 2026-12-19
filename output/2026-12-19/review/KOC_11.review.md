# 2026-12-19 KOC_11 詳細反省（自動・実購入なし）

- 公式着順：4-3-5-6-7（上位3頭 [4, 3, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 5040／損益 4340／PFS 720.0%
- 参照：{"revision": "KOC_11.r2", "ticket_sha256": "3892dcc697460e10cc7580230cce4a15c3f271cc6725c1162e7ad6e24b76b4e8", "frozen_at": "2026-12-19T19:37:26.857384+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 26090／損益 20090／PFS 434.8%
- 参照：{"final_receipt_sha256": "66a5793fffc68cb111b3d8d8e505b87a89c64a9759090330eb49f26cdf6ba7ea", "result_receipt_sha256": "cdf45307fe77524d13b5888330e50ee30ffd63cb158fefb91f7715c3cc49d8ae", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a06118b6ae203dad011be4102a1961a95f11c8847fdb809d545c9697d475ab2a", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 26090, "pfs": 248.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-19T10:47:21.078043+00:00", "source_receipt_sha256": "bad900d1836d35929fc410d08efe4bf08d493941cc994c4f7097b8ee89843194", "signed_final_at": "2026-12-19T10:47:33.698470+00:00", "delivered_ticket_sha256": "888c4971bb53d9f0cfca50cdf2db9fecb56ba504730abb9a930378fa7a04d2ac", "settled_ticket_sha256": "66a5793fffc68cb111b3d8d8e505b87a89c64a9759090330eb49f26cdf6ba7ea"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ウォーターレモン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 3, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 434.8, "profit_loss": 20090, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `347d0859e980b5f2`／Learning State `2364d2d0cf7e`</sub>
