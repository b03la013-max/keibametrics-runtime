# 2026-12-08 MIZ_09 詳細反省（自動・実購入なし）

- 公式着順：3-2-4-10-5（上位3頭 [3, 2, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 900／返還 0／払戻 3100／損益 2200／PFS 344.4%
- 参照：{"revision": "MIZ_09.r2", "ticket_sha256": "4e06e538eb1d6106087049ff1a4a49e123f0c177a72b0d57233785ddc2bb6fbe", "frozen_at": "2026-12-08T14:33:16.671492+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 27010／損益 21010／PFS 450.2%
- 参照：{"final_receipt_sha256": "e77b150db5ff7849dfa3266454aec8f440c98ac9bcd92ebcb78364d3ea2e7f7f", "result_receipt_sha256": "47b6b43b2bada1a06d4443e187f5d1a4355c48a45ac1f59b131fcba818252f09", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "eecc5f725befa753244c8b43e88b3ec9228110bcfd18636c4ee00b50d59392e1", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 27010, "pfs": 173.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T05:36:25.337368+00:00", "source_receipt_sha256": "deb0d0b0a66b595bb75d6dd5293062abaa02ce2c5a7da1d75d8aaeb94c4d399e", "signed_final_at": "2026-12-08T05:36:38.737362+00:00", "delivered_ticket_sha256": "0293c352d3ce9537d6b7422d7ab54d0007908e3851d7454b42dca6a93befb391", "settled_ticket_sha256": "e77b150db5ff7849dfa3266454aec8f440c98ac9bcd92ebcb78364d3ea2e7f7f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 450.2, "profit_loss": 21010, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4f97973fb304c594`／Learning State `e7a3657f6ef2`</sub>
