# 2026-12-18 KSM_02 詳細反省（自動・実購入なし）

- 公式着順：7-5-4-1-6（上位3頭 [7, 5, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1110／損益 -490／PFS 69.4%
- 参照：{"revision": "KSM_02.r2", "ticket_sha256": "2674762d2042ffe560338d8ef75f3ddc840646c0b3930e58849f0d048ec531e2", "frozen_at": "2026-12-18T10:17:26.978765+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1110／損益 -4890／PFS 18.5%
- 参照：{"final_receipt_sha256": "8344f10b466e01a006e67aba8027ec901f042a128d5c267b644f01295b75fb8a", "result_receipt_sha256": "3d15b0247cbf5672e00dc887348c4fd8ad782975d634515bcddf1682e344c89e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e5b959d8a4a061330888799b1ef9aa3d36baff1e469ca8a7b4426677b18bb234", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1110, "pfs": 12.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T01:46:07.763859+00:00", "source_receipt_sha256": "fa61e34a2a9183e3ca369fbde30ed95a73dc33aaa0a6cb577a816e5cbb2ed660", "signed_final_at": "2026-12-18T01:46:18.966691+00:00", "delivered_ticket_sha256": "ab87342ffddf9ec4e5188394828c06b99245a7f01ebecd1d45559d8c3e9112cf", "settled_ticket_sha256": "8344f10b466e01a006e67aba8027ec901f042a128d5c267b644f01295b75fb8a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 2, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 5, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 18.5, "profit_loss": -4890, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 18.5, "tickets": 60, "payout": 1110} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b0841e4e45f56788`／Learning State `9c42180a77d9`</sub>
