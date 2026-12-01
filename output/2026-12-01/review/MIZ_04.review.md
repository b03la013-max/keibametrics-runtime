# 2026-12-01 MIZ_04 詳細反省（自動・実購入なし）

- 公式着順：3-11-5-9-2（上位3頭 [3, 11, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 5／2着 1／3着 11；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 1600／返還 0／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"revision": "MIZ_04.r2", "ticket_sha256": "1d71a475da877fa60a1ea5ff04431bb6e80f4e9a461a1532fcf9ae939d68a23e", "frozen_at": "2026-12-01T12:45:09.927672+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 12；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 890／損益 -5110／PFS 14.8%
- 参照：{"final_receipt_sha256": "9ac9bb0cdf25afe883591cdf9abaa622586b20e9b10377ff87b03c13d911b5ac", "result_receipt_sha256": "2bff5e09b87fbd232fa81ba680b90a64eabe451b6a89b85e98bec4dfd4fb0316", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "16c117c697e98ac8cb194fc2d1d9148424e74b215cf1fbd1a063e8c19f7100d4", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 7720, "pfs": 49.5}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T04:22:17.102673+00:00", "source_receipt_sha256": "b0089e06a8c132cae3f10d756a079bb5fb545b81db5dd538f249860dfb8e3fb0", "signed_final_at": "2026-12-01T04:22:29.861551+00:00", "delivered_ticket_sha256": "2b100626fde8be9e2ae28c7d8bfffc851c1a90e5120a4cf1b8e607a4b240c45f", "settled_ticket_sha256": "9ac9bb0cdf25afe883591cdf9abaa622586b20e9b10377ff87b03c13d911b5ac"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 12, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 11, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 14.8, "profit_loss": -5110, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 14.8, "tickets": 60, "payout": 890} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `dc65a850b3f31a2a`／Learning State `bcddd58db2d9`</sub>
