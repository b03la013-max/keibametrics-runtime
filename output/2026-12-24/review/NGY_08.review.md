# 2026-12-24 NGY_08 詳細反省（自動・実購入なし）

- 公式着順：3-2-4-5-8（上位3頭 [3, 2, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 4480／損益 3780／PFS 640.0%
- 参照：{"revision": "NGY_08.r2", "ticket_sha256": "cd7a59455242ab99d582f1b92d76a1f7936943b44603d714a3b37666f7331b24", "frozen_at": "2026-12-24T17:36:00.495760+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 22920／損益 19920／PFS 764.0%
- 参照：{"final_receipt_sha256": "b6266ac1c129140c56c8050ddc8bc3e6186a375dde592600d5597c0102466518", "result_receipt_sha256": "4a8c0bd89c885b77c2820da74089259e72c58bc549290b33f461df0af78624db", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3eae834b522fab394196ad17c5a1a20a64a51211110e021ac8c2db3166f7aea3", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 22920, "pfs": 173.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T08:42:09.230881+00:00", "source_receipt_sha256": "37412299591c383115dfad52bb6c34c9522767d89dbb185a3e2cd3bf20d99a85", "signed_final_at": "2026-12-24T08:42:22.244870+00:00", "delivered_ticket_sha256": "7d2cd96e57fb4d23899c1a2248ba26645040cf1745737bac66a89257cb215031", "settled_ticket_sha256": "b6266ac1c129140c56c8050ddc8bc3e6186a375dde592600d5597c0102466518", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 764.0, "profit_loss": 19920, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `176b3fe3158a7fa6`／Learning State `b17abed44bb2`</sub>
