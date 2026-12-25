# 2026-12-25 KNZ_04 詳細反省（自動・実購入なし）

- 公式着順：6-10-7-1-3（上位3頭 [6, 10, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 9；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 9260／損益 8560／PFS 1322.9%
- 参照：{"revision": "KNZ_04.r2", "ticket_sha256": "8a0e61cad71d26f45ee6a79def05924aa8f602431046c8ea48335e352b9be5fe", "frozen_at": "2026-12-25T13:12:22.499734+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 500／損益 -2500／PFS 16.7%
- 参照：{"final_receipt_sha256": "9bfbaed6677240927cbaf4d0e4f6003621d25d123a8656c2934deef33c7e2aa2", "result_receipt_sha256": "013e10843ec01508f41da850a43c0de9e52abddde6db6c199d88c58a0b42cf00", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a98cbf59c5411a6916c48636a21611249dfd07910bc8ea56a3f54fed9c06fad8", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 23360, "pfs": 177.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T04:14:02.726048+00:00", "source_receipt_sha256": "5983b0237b341a40caebc13fc7693119c925d3bcc1776fb227a950a548e689ab", "signed_final_at": "2026-12-25T04:14:15.418506+00:00", "delivered_ticket_sha256": "32b0b47b0b15fbe474ba12cacf5237b94050ae65a204619fcb4017904c71ae0e", "settled_ticket_sha256": "9bfbaed6677240927cbaf4d0e4f6003621d25d123a8656c2934deef33c7e2aa2", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（イルクオーレ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 16.7, "profit_loss": -2500, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 16.7, "tickets": 30, "payout": 500} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f61f057e54b1dfb8`／Learning State `a7971b26d2eb`</sub>
