# 2026-12-21 MIZ_04 詳細反省（自動・実購入なし）

- 公式着順：5-10-3-2-4（上位3頭 [5, 10, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 7／3着 8；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_04.r2", "ticket_sha256": "0958f41b45f0bd5dbd7bf64ebb5983e7597980927ec3dbe37bfd79ea5d89542c", "frozen_at": "2026-12-21T11:27:36.496142+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 420／損益 -5580／PFS 7.0%
- 参照：{"final_receipt_sha256": "35657dd19fed2db7cf7dd7d25e8dd8eef14df2b4378df45e26a6e05e0b527bc2", "result_receipt_sha256": "54187b0c03f1c5e708bb83be36374847edcd2470614cc7f525b219a4aa26b1cf", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d5a0668de0c3f3ae4d99ba6bf01f43584763a2922d3b6d173371715a9ac0bfb4", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 2270, "pfs": 14.6}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T03:02:09.862699+00:00", "source_receipt_sha256": "9b71dc4a9500d38cdfff5bb8f3bf245dd27faca4f6519e6c414b42724547f1fb", "signed_final_at": "2026-12-21T03:02:24.670272+00:00", "delivered_ticket_sha256": "6557f5da4a9b5f088d89fc110ea1f70b04692e48b7a96f646d6fe2bbb98725b5", "settled_ticket_sha256": "35657dd19fed2db7cf7dd7d25e8dd8eef14df2b4378df45e26a6e05e0b527bc2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 10, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 7.0, "profit_loss": -5580, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 7.0, "tickets": 60, "payout": 420} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `833dc0d7b867ad8f`／Learning State `bb9ae8d77ad8`</sub>
