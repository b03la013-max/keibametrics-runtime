# 2027-01-02 KAW_12 詳細反省（自動・実購入なし）

- 公式着順：7-13-9-11-5（上位3頭 [7, 13, 9]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 10／2着 6／3着 5；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_12.r2", "ticket_sha256": "aa92604fda406959ea9ef25b2c76b58e10f211db46f471682d0994f071298ea8", "frozen_at": "2027-01-02T16:27:26.725463+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 55850／損益 49850／PFS 930.8%
- 参照：{"final_receipt_sha256": "0b05697a2865de3a2ceaeb93afbf05cb854d846394730adfddc94d3fae16b19e", "result_receipt_sha256": "ce825133bba9599eb602e8bfba552c0ed93a8dae1680bddc9d5ba75dbacd87ac", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b33447ff9b44a2a70d8ed6f76eadef697c42424c01a45b050c601877f18ca4b9", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 411460, "pfs": 2285.9}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T07:29:57.875163+00:00", "source_receipt_sha256": "94d9c7294ffe3c672a947a493296a260263d082774532f7acc4963496fff5dd2", "signed_final_at": "2027-01-02T07:30:15.515795+00:00", "delivered_ticket_sha256": "e67fa423419202821bd7f6e7b9c614a03b94f146fdef979ef8492929b91054d3", "settled_ticket_sha256": "0b05697a2865de3a2ceaeb93afbf05cb854d846394730adfddc94d3fae16b19e", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 1, "HPI-L": 4}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 13, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 930.8, "profit_loss": 49850, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `00f83d24ffbae78b`／Learning State `426cee1dab4f`</sub>
