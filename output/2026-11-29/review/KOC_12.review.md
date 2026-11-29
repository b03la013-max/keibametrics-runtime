# 2026-11-29 KOC_12 詳細反省（自動・実購入なし）

- 公式着順：3-9-4-6-2（上位3頭 [3, 9, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 3／3着 7；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_12.r2", "ticket_sha256": "82312119e2cdcc3074458b41b7091690ce5f53cc5e91dc318a537f4a08d4eb93", "frozen_at": "2026-11-29T20:05:02.171130+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 31180／損益 25180／PFS 519.7%
- 参照：{"final_receipt_sha256": "76d542865f3a3cf63494cd6651bbcf399cfeb8c2bedd6078032ebc88bf03ff5e", "result_receipt_sha256": "69834f008a52828e2a49b6be9b654b6fffd8d808efcb36997791be04816d4cae", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a451139109bcedad7e8058b18c621c7009371d2e1b754f0eb1bdc6a5eeac6acc", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 31180, "pfs": 216.5}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T11:41:14.251074+00:00", "source_receipt_sha256": "78b9e19030a2774a3975dbe2d32b388cc5aa63115ccd4ef4e55417b9f73a7ec5", "signed_final_at": "2026-11-29T11:41:26.743664+00:00", "delivered_ticket_sha256": "66d56e01a598c1659f4b27f90fbe9592d1255b3c162c7623b2eb739bf8a5efb4", "settled_ticket_sha256": "76d542865f3a3cf63494cd6651bbcf399cfeb8c2bedd6078032ebc88bf03ff5e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 4, "T3I-L": 6, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 9, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 519.7, "profit_loss": 25180, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8d061899660c834d`／Learning State `5fa917ba9825`</sub>
