# 2026-12-04 KSM_01 詳細反省（自動・実購入なし）

- 公式着順：3-7-6-1-10（上位3頭 [3, 7, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1080／損益 -520／PFS 67.5%
- 参照：{"revision": "KSM_01.r2", "ticket_sha256": "3e895eab8116a4211d6a5b377381aeb340dc45a549a6fc0c2637e646ce2fa990", "frozen_at": "2026-12-04T09:45:20.602385+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2100／損益 -3900／PFS 35.0%
- 参照：{"final_receipt_sha256": "a78fc4a910e16043031cf831c63ca4bfc74e83c4095fb07802d244cdcb78454a", "result_receipt_sha256": "eac6e2dbc09a1f3d301f8dbaf256b55437ce76ffb49f463bb1ac887775d06b48", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5a469dafef7a85792281d101b8345ef160c27d12bf9cf0c6eb6b4e4d60331a49", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2100, "pfs": 15.9}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T01:20:19.549802+00:00", "source_receipt_sha256": "b9e3bb619b4319a9fc9fe098e9d3ab7bbc662a0f6dffcc93393a065e07fd394e", "signed_final_at": "2026-12-04T01:20:30.862791+00:00", "delivered_ticket_sha256": "7d82c1f3aa08a3041895bb842b574960216eaa957ede120a851174a8f4b51eb8", "settled_ticket_sha256": "a78fc4a910e16043031cf831c63ca4bfc74e83c4095fb07802d244cdcb78454a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 3, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 7, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 35.0, "profit_loss": -3900, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 35.0, "tickets": 60, "payout": 2100} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `91ab9eaba647dbd4`／Learning State `007a2b50bfea`</sub>
