# 2026-12-02 KSM_09 詳細反省（自動・実購入なし）

- 公式着順：6-5-11-10-8（上位3頭 [6, 5, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 5／2着 6／3着 3；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "KSM_09.r2", "ticket_sha256": "3a20448f47c42e62b3738cff86e0e8af311915c50659188d8b2ff12ccd84754f", "frozen_at": "2026-12-02T13:50:09.976192+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 9／2着 5／3着 1；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6470／損益 470／PFS 107.8%
- 参照：{"final_receipt_sha256": "bf37b57f88c5bc2d2f9f5ae2611106e77a387077b638541c1c6e7c3ce16c1455", "result_receipt_sha256": "97831e8c4936e5e46b535160d33da6ea256d88bf23572bc5b148a6ef96fe27b5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "543853e55f7ed1ca3fa96eb17f8a5b1d33d934d717b10ebf0d635f656af742f5", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-02T05:27:20.356895+00:00", "source_receipt_sha256": "e9aca3c9cfbbea9694814671c1781516f5963b4319ca83f26733b61145df7f2b", "signed_final_at": "2026-12-02T05:27:33.466945+00:00", "delivered_ticket_sha256": "cfe71e4f18ffa1e1aef3930de50adc253c5ff7389d8b796d530d97d6096ac199", "settled_ticket_sha256": "bf37b57f88c5bc2d2f9f5ae2611106e77a387077b638541c1c6e7c3ce16c1455"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 6, "T3I-L": 10, "HPI-L": 7}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 9, "second_pre_rank": 5, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 11], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 107.8, "profit_loss": 470, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 9, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `70cc0a3c5e9b3a52`／Learning State `0392820011f2`</sub>
