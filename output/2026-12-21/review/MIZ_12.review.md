# 2026-12-21 MIZ_12 詳細反省（自動・実購入なし）

- 公式着順：10-9-8-2-4（上位3頭 [10, 9, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 8／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 680／損益 -20／PFS 97.1%
- 参照：{"revision": "MIZ_12.r2", "ticket_sha256": "71cc7ae6f9c99edb4e2c9bc4da650258d61ae3bb37db8038107e182ec5aa1984", "frozen_at": "2026-12-21T16:19:23.018940+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1000／損益 -5000／PFS 16.7%
- 参照：{"final_receipt_sha256": "29a400e64a2e5396eb2389841138f425aa960232830d33a1bb8c89b8bd162a8c", "result_receipt_sha256": "ced2b3d151faad7db600535cfa886990ac6b822bb61678bbae13cda0a5f89400", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "526fd1aba4f037257e09c21afb66b0b1b0f8f949cdf27b2511f85107a68f9111", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1000, "pfs": 7.6}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T07:48:00.340564+00:00", "source_receipt_sha256": "1248e267921987dcf5e5062862aea25b69377c78f7cc314a0879a74647729476", "signed_final_at": "2026-12-21T07:48:13.653612+00:00", "delivered_ticket_sha256": "c9fff7fdeec872e4bc599b0823a970f73eb18b28c67533321a4f3192f48da2fc", "settled_ticket_sha256": "29a400e64a2e5396eb2389841138f425aa960232830d33a1bb8c89b8bd162a8c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 9, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 16.7, "profit_loss": -5000, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 16.7, "tickets": 60, "payout": 1000} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5e58a74f4f39332d`／Learning State `5e69c25ff1f1`</sub>
