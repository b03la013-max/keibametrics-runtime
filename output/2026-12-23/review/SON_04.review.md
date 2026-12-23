# 2026-12-23 SON_04 詳細反省（自動・実購入なし）

- 公式着順：5-6-10-3-1（上位3頭 [5, 6, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 5460／損益 3860／PFS 341.2%
- 参照：{"revision": "SON_04.r2", "ticket_sha256": "e4b1836bb982918412661d46794fc1d6cb5224799e396007f405d7db6de6d9c5", "frozen_at": "2026-12-23T11:32:08.808382+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 420／損益 -2580／PFS 14.0%
- 参照：{"final_receipt_sha256": "45303b837f0356d1d45f054dddb00f905c2651e947bfb7e5fc967c1414fa19b6", "result_receipt_sha256": "eb8eb9277318455d96496ea0121bae979b4cc20ec3bf4863fb24f4052ff5b5dd", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7b3f889da535b9863274a4b5c27cbb102ec7aa3d55f96097b0b62b4c50590ad4", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3870, "pfs": 29.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T02:34:09.741462+00:00", "source_receipt_sha256": "1169779e2a3bf046cbc299ca9a1bd24777fd79f76fcdb5466c6c977cd9fb9ff9", "signed_final_at": "2026-12-23T02:34:20.374227+00:00", "delivered_ticket_sha256": "54cba748419346326979e841eaeb8d4f360a522099288cce73dc17b4a1f56072", "settled_ticket_sha256": "45303b837f0356d1d45f054dddb00f905c2651e947bfb7e5fc967c1414fa19b6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 7, "T3I-L": 9, "HPI-L": 5}, "ruled_neutral_share": 0.034} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 6, 10], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 14.0, "profit_loss": -2580, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 14.0, "tickets": 30, "payout": 420} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `97a61efc70338c14`／Learning State `5a412201c14b`</sub>
