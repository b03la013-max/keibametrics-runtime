# 2026-12-29 SON_11 詳細反省（自動・実購入なし）

- 公式着順：3-10-2-11-8（上位3頭 [3, 10, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 7／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_11.r2", "ticket_sha256": "8ecf4037b33b17bcc9790bac78cb632121ac37cc79ecc98147091f91d0faa5bb", "frozen_at": "2026-12-29T15:18:18.932912+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 25410／損益 19410／PFS 423.5%
- 参照：{"final_receipt_sha256": "e27637c25fe38dd7ca2c7612facea6c673eaab2cb0f61a066a695a540930d0b2", "result_receipt_sha256": "545f29ce7498fa0fe613a2f6cb1d6925e100322410d461330370a275b8f57fbb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "27494b87b417e503bb7c61e905789f5056a5681c548bed7e1adbe34401f3a001", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 76980, "pfs": 534.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T06:34:26.731578+00:00", "source_receipt_sha256": "a2211fc27e7cb0fd6e6ba1339e2619bbf9ae2f4bb36af09d751fa72ae851326b", "signed_final_at": "2026-12-29T06:34:37.409096+00:00", "delivered_ticket_sha256": "f96830806adcc8a862966930cdc724590406dd4e8e6005d8384fa3ee771fafb2", "settled_ticket_sha256": "e27637c25fe38dd7ca2c7612facea6c673eaab2cb0f61a066a695a540930d0b2", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 10, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 423.5, "profit_loss": 19410, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c37d9b4e2c13e29d`／Learning State `42f80bb7742f`</sub>
