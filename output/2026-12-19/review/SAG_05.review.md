# 2026-12-19 SAG_05 詳細反省（自動・実購入なし）

- 公式着順：2-5-10-7-1（上位3頭 [2, 5, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1400／損益 700／PFS 200.0%
- 参照：{"revision": "SAG_05.r2", "ticket_sha256": "0f70b03daacf03fcb7d5ea6e1158e24fdcf34228588cc103f38c5ed980f180bc", "frozen_at": "2026-12-19T16:53:55.057447+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5560／損益 -440／PFS 92.7%
- 参照：{"final_receipt_sha256": "24f974f4e6feb8dc011e401031c7398230452e718b29e735394c380b7d70390e", "result_receipt_sha256": "6b946fd2fc258b1dc8552b4f6e7b28f0049ba0d2c0f7bd89ac033474aee06d56", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "60e0f143de12dd6e88885998549ca8b4939d85a88a5316b648b9c769dfab0d6d", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 5560, "pfs": 38.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-19T08:02:08.558205+00:00", "source_receipt_sha256": "44df795dd737b8e4794330284ac5ba7fa4a44671a2926dac076130af098969f3", "signed_final_at": "2026-12-19T08:02:21.984024+00:00", "delivered_ticket_sha256": "bab92eed0b18a4103adae9631a124714c219065f6a0438a68620168f97efaa10", "settled_ticket_sha256": "24f974f4e6feb8dc011e401031c7398230452e718b29e735394c380b7d70390e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 4, "SRI-L": 3, "T3I-L": 7, "HPI-L": 3}, "ruled_neutral_share": 0.075} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 92.7, "profit_loss": -440, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 92.7, "tickets": 60, "payout": 5560} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b11275ccd79ec85d`／Learning State `3a8e5da5f0b1`</sub>
