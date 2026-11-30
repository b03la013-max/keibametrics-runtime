# 2026-11-30 MIZ_07 詳細反省（自動・実購入なし）

- 公式着順：5-2-11-12-10（上位3頭 [5, 2, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 5／3着 7；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_07.r2", "ticket_sha256": "a86ce01ce14beff20644929a0e05c75b1b2bac61ff937e7c436f44e557d83491", "frozen_at": "2026-11-30T14:25:10.016688+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 610／損益 -5390／PFS 10.2%
- 参照：{"final_receipt_sha256": "5ebd7d6e23f06b18c5260474d996eee235bb6d4f8565d8f523fc82a7fa0a1d72", "result_receipt_sha256": "ef2723a1d00b79631034da6948268509c83e2a6fdecfb9ea3c6f2b392f6e1f55", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b124ac24daf2ef9731d8b752e81112e47f1618385fe47b4a1b01d5177630b234", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 3220, "pfs": 20.6}, "effective_revision": "REVISION_1", "source_at": "2026-11-30T05:29:43.517597+00:00", "source_receipt_sha256": "164813b79e8773d5bd26ab611d6dbbdbccfd651539c18cb2da9a998a2cf0a64d", "signed_final_at": "2026-11-30T05:29:56.099803+00:00", "delivered_ticket_sha256": "299ceb4f9d291a4b7dd0938c913a2cabbc81fa497f92a5f8220313d67965bf4a", "settled_ticket_sha256": "5ebd7d6e23f06b18c5260474d996eee235bb6d4f8565d8f523fc82a7fa0a1d72"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 2, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 2, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 10.2, "profit_loss": -5390, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 10.2, "tickets": 60, "payout": 610} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a2679b3ff9c0dfa9`／Learning State `67a31d89d055`</sub>
