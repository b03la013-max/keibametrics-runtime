# 2026-12-15 MIZ_12 詳細反省（自動・実購入なし）

- 公式着順：10-5-9-1-2（上位3頭 [10, 5, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 6／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 320／損益 -380／PFS 45.7%
- 参照：{"revision": "MIZ_12.r2", "ticket_sha256": "6391e34a4f8c14cf48a41f9febf5f764156784ee216e4a01b12280b063e71347", "frozen_at": "2026-12-15T16:08:09.175086+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 5770／損益 2770／PFS 192.3%
- 参照：{"final_receipt_sha256": "6eef031ec76d9b83c364365d403939855e1e2079a268dc4344210e0d7ef07ed5", "result_receipt_sha256": "c8698332b9f80ff13af12cee175cfa116f5a9287662f96d8670c9149eb7e55ce", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "be2f182a0ce60b489a93776e3cf0e2e588ba82b466beec3b2e9ae1db5bf16c00", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 33390, "pfs": 214.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T07:12:21.898834+00:00", "source_receipt_sha256": "3c33eb8edddac05a038031d78b42e121e17f884632b25d0cf3ddd7cd4310891a", "signed_final_at": "2026-12-15T07:12:32.807862+00:00", "delivered_ticket_sha256": "ec2ccc585dda384d2c51b7a5fe9091e1d5078189a6231ead744df2a5cd0eef7c", "settled_ticket_sha256": "6eef031ec76d9b83c364365d403939855e1e2079a268dc4344210e0d7ef07ed5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 5, "T3I-L": 2, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 5, 9], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 192.3, "profit_loss": 2770, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `88b1bc0ea23c8361`／Learning State `143b6734b9a6`</sub>
