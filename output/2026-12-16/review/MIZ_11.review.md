# 2026-12-16 MIZ_11 詳細反省（自動・実購入なし）

- 公式着順：5-11-6-8-12（上位3頭 [5, 11, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 0／払戻 1540／損益 740／PFS 192.5%
- 参照：{"revision": "MIZ_11.r2", "ticket_sha256": "4363368aeb56b8257e427baa1f60588d86145a14986ff0b6cb62f3c94799242d", "frozen_at": "2026-12-16T15:52:18.486381+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1080／損益 -1920／PFS 36.0%
- 参照：{"final_receipt_sha256": "6c7acc980f16df88da97e1dc7a51b3cd66ce8f4b61cf6e0c5c88f63754509038", "result_receipt_sha256": "0ac62f78e21671833f068deaed404c8bff59e07e6ef327f8eec3ef8318ff454c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7e1ff42768e0f927c73b7d1eab4e48ab18e377038f2b592b2115c4a0d4000a30", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 8940, "pfs": 57.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T06:55:22.243227+00:00", "source_receipt_sha256": "04618508d0b98f5f267f97064cfea42b33fe45551f977df671b5809f21768e3d", "signed_final_at": "2026-12-16T06:55:37.254215+00:00", "delivered_ticket_sha256": "c37a3da290b78bb300b8d81d658439448fbf96ee8192e5e0d3b846ebbe2c7789", "settled_ticket_sha256": "6c7acc980f16df88da97e1dc7a51b3cd66ce8f4b61cf6e0c5c88f63754509038"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 11, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 36.0, "profit_loss": -1920, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 36.0, "tickets": 30, "payout": 1080} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `21b5fdf9eb184520`／Learning State `fd17f70510fd`</sub>
