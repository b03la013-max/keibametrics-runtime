# 2026-12-31 OHI_07 詳細反省（自動・実購入なし）

- 公式着順：1-4-14-9-6（上位3頭 [1, 4, 14]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 10；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 94390／損益 93690／PFS 13484.3%
- 参照：{"revision": "OHI_07.r2", "ticket_sha256": "a138b27afcd5467cc977efde6a1d58ead3906e356653c99ff2defc170641d752", "frozen_at": "2026-12-31T13:47:48.905489+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 7760／損益 1760／PFS 129.3%
- 参照：{"final_receipt_sha256": "7fb6ccb337969806908295707becd5c0cd8ecb6c577190ef55e8a330b127c2e1", "result_receipt_sha256": "71339dd1d318862f7da16e6341de69b8ede936558a0749964180d64da9de3a5e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "808efc74537e88a17d8536b8d5501e18370a53b155e27c3ee7da1196dfd58431", "signed_final_ticket_count": 204, "signed_final_total_investment": 20400, "signed_final_settlement": {"invest": 20400, "refund": 0, "effective_invest": 20400, "payout": 206250, "pfs": 1011.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T04:51:36.223461+00:00", "source_receipt_sha256": "2157cfc0d2a575664e7a766e360dad117959acd49ab763aefaab91956b4636fe", "signed_final_at": "2026-12-31T04:51:47.825879+00:00", "delivered_ticket_sha256": "858d9d0f09014a15995bd26fed8e0affa82702e67f46c725ae5e8da363566a34", "settled_ticket_sha256": "7fb6ccb337969806908295707becd5c0cd8ecb6c577190ef55e8a330b127c2e1", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.106} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補7頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 4, 14], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 129.3, "profit_loss": 1760, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7a735b8a80a3a193`／Learning State `bfe9c40e08fb`</sub>
