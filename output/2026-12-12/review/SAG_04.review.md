# 2026-12-12 SAG_04 詳細反省（自動・実購入なし）

- 公式着順：10-6-1-9-3（上位3頭 [10, 6, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 650／損益 -50／PFS 92.9%
- 参照：{"revision": "SAG_04.r2", "ticket_sha256": "e7c800a06913e473e5c8db58c0c7f48c016c89c2ccaefaac3657780b2e8ca0b2", "frozen_at": "2026-12-12T15:40:17.254045+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 2020／損益 -980／PFS 67.3%
- 参照：{"final_receipt_sha256": "178c5461452c6e90fd6f92b38df51b81d986194081813c4ef07c5212761e4725", "result_receipt_sha256": "e8c2e4bd83041c6cfb0d99942e73305c66f656ebe6b7a8904f6d587e19906525", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "358adb8d1b7be2b1afde2594d02b98007964a2af84568030bf7ccd8b85f792da", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2020, "pfs": 15.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-12T06:45:48.024698+00:00", "source_receipt_sha256": "25ca7cf60a754ff8bd065162917cf921c32b7aeb30a301135721cd771aee8354", "signed_final_at": "2026-12-12T06:46:00.410398+00:00", "delivered_ticket_sha256": "2ff0129514ca0c39d06054363c30a20841803a2797e190cc6593661b1c158ecb", "settled_ticket_sha256": "178c5461452c6e90fd6f92b38df51b81d986194081813c4ef07c5212761e4725"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 6, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 67.3, "profit_loss": -980, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 67.3, "tickets": 30, "payout": 2020} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `acf2bc181e8e3556`／Learning State `4fab47545369`</sub>
