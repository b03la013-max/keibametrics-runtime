# 2026-12-05 SAG_11 詳細反省（自動・実購入なし）

- 公式着順：6-2-8-7-5（上位3頭 [6, 2, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 7；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 120／損益 -580／PFS 17.1%
- 参照：{"revision": "SAG_11.r2", "ticket_sha256": "41c3c53420846cc2a2ff70670a3b149e80e4f85b4d4e20c7be9e2f6ffdce483e", "frozen_at": "2026-12-05T19:25:15.334336+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 7610／損益 1610／PFS 126.8%
- 参照：{"final_receipt_sha256": "153135c90d4542720fc4ea50bb07d9c47889899d0dc2f435fa1db4ae7ca6a72f", "result_receipt_sha256": "72d377ceb726ab520dd3e146fe2959efe5bfd60c232dad70a3232a4831781901", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7566cf44bf85297fb873b92a9d3d81d1df7e708841c0a63735f64d27542bb814", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 7610, "pfs": 72.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-05T10:30:14.451603+00:00", "source_receipt_sha256": "97589cf817064633ef8ba820fc51e112e0f08b7ecdeddc9663caaa8a55a17d5b", "signed_final_at": "2026-12-05T10:30:27.540334+00:00", "delivered_ticket_sha256": "1493b50986038208fef83ea0441832aaea41767bc2d7d86e574136b04013cdda", "settled_ticket_sha256": "153135c90d4542720fc4ea50bb07d9c47889899d0dc2f435fa1db4ae7ca6a72f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.078} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 2, 8], "rescues": [], "supports": ["ORDERED_PAIR_CONFIRMED"], "misses |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 126.8, "profit_loss": 1610, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3d2be94257b13594`／Learning State `3d68f697c542`</sub>
