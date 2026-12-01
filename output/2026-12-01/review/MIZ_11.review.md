# 2026-12-01 MIZ_11 詳細反省（自動・実購入なし）

- 公式着順：4-10-1-7-2（上位3頭 [4, 10, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 590／損益 -110／PFS 84.3%
- 参照：{"revision": "MIZ_11.r2", "ticket_sha256": "5702ab28a26a8bca01799cfd1d11e90052e5eba73fe1231e411c56a018fe36cd", "frozen_at": "2026-12-01T16:45:15.117221+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 320／損益 -5680／PFS 5.3%
- 参照：{"final_receipt_sha256": "e208310e4194b9f89245eacf3758e39361f79a9b4e4c75d87f20954c58fb5c16", "result_receipt_sha256": "615dffb54d74dd64f262a016a770b30f9d875018fbf84f3f1791a3ec269484d1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c503453b12341728cdd6df2dff7736eb4773d120095d7b8a04c3cd0bb958ab2a", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1360, "pfs": 10.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T08:22:15.009524+00:00", "source_receipt_sha256": "6bab9a894933a7ecd3dc52c7d138ebd09241f856ca62e61807b0105b247a82be", "signed_final_at": "2026-12-01T08:22:26.793372+00:00", "delivered_ticket_sha256": "640309c594aa402f13e82a36439374f66fb5b596050a711fb338471d67f9850a", "settled_ticket_sha256": "e208310e4194b9f89245eacf3758e39361f79a9b4e4c75d87f20954c58fb5c16"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 10, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 5.3, "profit_loss": -5680, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 5.3, "tickets": 60, "payout": 320} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a9dc5e954018d10f`／Learning State `37c26a63d802`</sub>
