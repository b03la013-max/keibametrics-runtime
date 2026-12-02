# 2026-12-02 OHI_09 詳細反省（自動・実購入なし）

- 公式着順：1-3-10-6-7（上位3頭 [1, 3, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1280／損益 580／PFS 182.9%
- 参照：{"revision": "OHI_09.r2", "ticket_sha256": "c5527a94c30d853e92e53b7c5cef6c7b248517383874bbaf20d9b919e1400cdb", "frozen_at": "2026-12-02T18:10:17.282650+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 12460／損益 6460／PFS 207.7%
- 参照：{"final_receipt_sha256": "14d47abff678947b9f902bf90df456f6bbc636401cff90924db54ea0a1c92b16", "result_receipt_sha256": "bccde0f6d8fb04b268e7a33b55176a69586ff759374961bf5f3489cd357466fe", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "655755e31a6837cdf85e0e7ae8cf3357b0cf7fe8fb0853a087f9605f2781e9c8", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 12460, "pfs": 94.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-02T09:14:30.111549+00:00", "source_receipt_sha256": "305e63865069bff76e77d04e20dfb7632c4f66fd3b33321a13a0d512c8c782fb", "signed_final_at": "2026-12-02T09:14:41.385153+00:00", "delivered_ticket_sha256": "908c7087cfb87e0a78d1f4019f4102de69cf216ec242264abb78710a69c46234", "settled_ticket_sha256": "14d47abff678947b9f902bf90df456f6bbc636401cff90924db54ea0a1c92b16"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 3, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 207.7, "profit_loss": 6460, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0d5fe47bc9035bb1`／Learning State `9c4a0831a5fe`</sub>
