# 2026-12-27 KNZ_08 詳細反省（自動・実購入なし）

- 公式着順：12-1-3-7-5（上位3頭 [12, 1, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 7／3着 6；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 750／損益 50／PFS 107.1%
- 参照：{"revision": "KNZ_08.r2", "ticket_sha256": "623a11f768cabecd61d32893ad88969f88705ec5cba54d76df4216aa3061a4db", "frozen_at": "2026-12-27T16:47:09.010719+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 37920／損益 31920／PFS 632.0%
- 参照：{"final_receipt_sha256": "d819c27ba8857523c8dd1f29e25588595873f9ec0cf0d7456eabde9fb7e25547", "result_receipt_sha256": "e235807aac4c24eaefc461a9b4e7100821032154b5c6d8d5e1101d61c620d40c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7cca80d98c8b8c34365efa0bd54d5f702d0d8bd677e8e6836cb7d680315ac8be", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 27750, "pfs": 177.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-27T07:50:18.676481+00:00", "source_receipt_sha256": "30f35b7c3c041a9aad4247051846da7253bd2ad18ce6a4a9b54657bfd1695b64", "signed_final_at": "2026-12-27T07:50:33.352227+00:00", "delivered_ticket_sha256": "2b130096deecfa8ae90a380befaae0855641f35d2f8da44ed3bb2331f334a04c", "settled_ticket_sha256": "d819c27ba8857523c8dd1f29e25588595873f9ec0cf0d7456eabde9fb7e25547", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 1, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 632.0, "profit_loss": 31920, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f04b3082b45b8bdb`／Learning State `36c3c5423f9c`</sub>
