# 2026-12-26 SAG_01 詳細反省（自動・実購入なし）

- 公式着順：2-3-1-12-9（上位3頭 [2, 3, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 6／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_01.r2", "ticket_sha256": "87222a764b1f6420f0dec6efbcf9c43e855eb4838e5a3abcc25ba5bae0df66df", "frozen_at": "2026-12-26T14:07:26.402581+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 225980／損益 219980／PFS 3766.3%
- 参照：{"final_receipt_sha256": "a967b8146707ca27416811f1a83fba9f960ed8480c91803f41d64ca9069ddcdc", "result_receipt_sha256": "92538a8479e11641a7d6b0429f817d612546ebf39a5731a3f7b68657f389ed67", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fcf14d1a241c62c421b52a854ae8cd513e918d930df3d68a97c399b664a159a2", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 225980, "pfs": 1448.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T05:09:39.931792+00:00", "source_receipt_sha256": "5b94665969551569595c57360b6726c3eb9f3f9180974138463a23116989c053", "signed_final_at": "2026-12-26T05:09:54.523771+00:00", "delivered_ticket_sha256": "c26f90d0941feb1a93105279f61225bc71a85a340beeb0c807413d8af4591a5e", "settled_ticket_sha256": "a967b8146707ca27416811f1a83fba9f960ed8480c91803f41d64ca9069ddcdc", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（タルボステソーロ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 3, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 3766.3, "profit_loss": 219980, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ca853db33bd28056`／Learning State `3f8b7fb5a7f6`</sub>
