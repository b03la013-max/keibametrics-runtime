# 2026-12-14 KAW_11 詳細反省（自動・実購入なし）

- 公式着順：1-5-12-2-10（上位3頭 [1, 5, 12]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 9／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 150／損益 -550／PFS 21.4%
- 参照：{"revision": "KAW_11.r2", "ticket_sha256": "1aa2a9db7fbeb15fe02123fac54efa70a66beeeb344908f8819f0a91864233bb", "frozen_at": "2026-12-14T19:32:21.134017+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 6／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 5750／損益 2750／PFS 191.7%
- 参照：{"final_receipt_sha256": "0682ebf7dad8fe2f30ad1f1e79f880bc20bc826962260e8485016947a6044425", "result_receipt_sha256": "c99c9b7256075c1205e0f4479ccbd8230391cc57fcf4abb79afde75c5d132d67", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9b5f2f7279b68b36e437c1b3977f179173e7b307e38ad54e53e127f366ccae0a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 17350, "pfs": 120.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T10:38:37.316076+00:00", "source_receipt_sha256": "1bcd94a3104b00a23c3e606e33d39c5f6b45f9ce7d3a8534da1842f81e56ef2c", "signed_final_at": "2026-12-14T10:38:49.967138+00:00", "delivered_ticket_sha256": "a8aee557912c9985ae4c49b0c9074c53c833e116ad6149e33ee29d49c8ac23f6", "settled_ticket_sha256": "0682ebf7dad8fe2f30ad1f1e79f880bc20bc826962260e8485016947a6044425"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [6]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 8, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 6, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 5, 12], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 191.7, "profit_loss": 2750, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `151a43b2aba775a4`／Learning State `127791bf39a1`</sub>
