# 2026-12-31 MIZ_01 詳細反省（自動・実購入なし）

- 公式着順：10-3-11-9-7（上位3頭 [10, 3, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 10／3着 9；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 260／損益 -440／PFS 37.1%
- 参照：{"revision": "MIZ_01.r2", "ticket_sha256": "04b82e5dd9e23a3093eb87e3020231f9e5875e7c9d4dd90e22e3c42e1351e8ad", "frozen_at": "2026-12-31T09:45:14.521672+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 11530／損益 5530／PFS 192.2%
- 参照：{"final_receipt_sha256": "a6ebef076143925a2daa9e4e10f724496be9fae8ad1d3a7468cd50fe47ab3487", "result_receipt_sha256": "5d06bc9302543a8d2f09d99312e70b54af23ca7110e30cb176c7cced11d8fd68", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8e7fc246efeb2633dba0699ec4ad4788c30bf14ecf1c59644d7b7e5e16f98b3d", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 9810, "pfs": 68.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T00:46:49.326360+00:00", "source_receipt_sha256": "809035b13eefd859c35cc1d5991fd207049f11c863e70bc79b19d7cc3344a7c5", "signed_final_at": "2026-12-31T00:46:58.713362+00:00", "delivered_ticket_sha256": "ff8b0ae635a764e428b8cc5380fd8707ae77140b21c37148a4326133a3cb021e", "settled_ticket_sha256": "a6ebef076143925a2daa9e4e10f724496be9fae8ad1d3a7468cd50fe47ab3487", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.172} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 3, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 192.2, "profit_loss": 5530, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.172} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `fea1ecc1e532eed9`／Learning State `598a4b82e3b4`</sub>
