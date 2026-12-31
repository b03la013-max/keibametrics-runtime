# 2026-12-31 SON_09 詳細反省（自動・実購入なし）

- 公式着順：3-8-10-11-5（上位3頭 [3, 8, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 390／損益 -310／PFS 55.7%
- 参照：{"revision": "SON_09.r2", "ticket_sha256": "dcf45f3b58bf4f326285628ed3e016b938627be683cb9075a80caabdb1dec0aa", "frozen_at": "2026-12-31T14:24:53.085651+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1150／損益 -4850／PFS 19.2%
- 参照：{"final_receipt_sha256": "28df73caa1156f864f8485a4818dfe4b9580672c00966688f1988c216186aed7", "result_receipt_sha256": "c515e07bd7902688cda3c1a6fa56f5ee2c5bea9e5851f805be412ed93433017e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "21ffa0c9bc451d880cf6254b7c67ce5c7a960f0da8ff0e909518443c78c0d6ea", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 3020, "pfs": 21.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T05:35:15.391286+00:00", "source_receipt_sha256": "7f6cf1d13b90747b6cdf50029e959d5c7b9ac1a5fb500b272b11cf7c0100f59c", "signed_final_at": "2026-12-31T05:35:24.422786+00:00", "delivered_ticket_sha256": "df92d968056b0f3f5eee03a4256d715cc578d7e18458670fc6c352b5cdd5e7a8", "settled_ticket_sha256": "28df73caa1156f864f8485a4818dfe4b9580672c00966688f1988c216186aed7", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ユニバーサルラヴ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 8, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 19.2, "profit_loss": -4850, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 19.2, "tickets": 60, "payout": 1150} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2bc6b9f6b2b582bd`／Learning State `7858b3f71218`</sub>
