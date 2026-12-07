# 2026-12-07 NGY_02 詳細反省（自動・実購入なし）

- 公式着順：5-10-6-1-3（上位3頭 [5, 10, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 9；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_02.r2", "ticket_sha256": "e6c6b3a07be96ec693b2685bdef94be9334dee718b18a59f05374c8feb34363e", "frozen_at": "2026-12-07T14:17:17.408730+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 10；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1330／損益 -4670／PFS 22.2%
- 参照：{"final_receipt_sha256": "8d1a60c6836be01d4c83233ebc9b6568252897a82a9c2547c2861a83a8e1c8a3", "result_receipt_sha256": "170fc92576c191637343b689409e6bf274bd7ea0c15a8d3ce1c964eb6f27710a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "cabb798e9b8f5c2bcaeeeaf9eb8ac06fc2232bec848c45de96f0e4632cf2facb", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 4660, "pfs": 32.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T05:20:18.754194+00:00", "source_receipt_sha256": "825e7b0eff073b5882f9d41f6c32616433f861587bed0f276740f16c0fc86e02", "signed_final_at": "2026-12-07T05:20:30.939842+00:00", "delivered_ticket_sha256": "7da3c34b0a0bdc592663fa80b1b6d34d3454d07d4e1ba5c5928b557650fb6306", "settled_ticket_sha256": "8d1a60c6836be01d4c83233ebc9b6568252897a82a9c2547c2861a83a8e1c8a3"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 10, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 22.2, "profit_loss": -4670, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 22.2, "tickets": 60, "payout": 1330} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fe43a1c5d64d990b`／Learning State `dbc476eee60d`</sub>
