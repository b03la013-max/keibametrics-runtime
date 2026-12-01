# 2026-12-01 KNZ_06 詳細反省（自動・実購入なし）

- 公式着順：6-4-8-7-5（上位3頭 [6, 4, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 6／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 240／損益 -460／PFS 34.3%
- 参照：{"revision": "KNZ_06.r2", "ticket_sha256": "199b9ae9c4806ef63f5adc9cde120b874512b7d70d60d5cee55bb7b7e89161af", "frozen_at": "2026-12-01T16:20:12.994907+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 1／3着 5；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1080／損益 -4920／PFS 18.0%
- 参照：{"final_receipt_sha256": "d96e9c81cec3864b288a9f7c6bfff23cb3faab19791219c2a3d2565ab6bffd7f", "result_receipt_sha256": "78a13415439261e1650bd2fc0cb14f12e28794379418e7e1d258ea62b4992541", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a263fc8bc9349ec01882f3a0198c804d8e4c52b4ec190d2c7e66286e56437dd4", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T07:57:14.496534+00:00", "source_receipt_sha256": "a4091f26ea0546a298d313352590894758d9c40dce4e58abbbc6885602a7f2bf", "signed_final_at": "2026-12-01T07:57:25.827032+00:00", "delivered_ticket_sha256": "e28430ec2aa1ceb4f58026493df27b2e95372e789f4f4cf1ade706431232d81f", "settled_ticket_sha256": "d96e9c81cec3864b288a9f7c6bfff23cb3faab19791219c2a3d2565ab6bffd7f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 4, 8], "rescues": ["WINNER_ROLE_RESCUE", "ORDERED_PAIR_RESCUE", "PAIR |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 18.0, "profit_loss": -4920, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": ["TPI-L ranked the winner #1", "SRI-L ranked the winne | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 18.0, "tickets": 60, "payout": 1080} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bf5b616237681cf2`／Learning State `6b824a4156a1`</sub>
