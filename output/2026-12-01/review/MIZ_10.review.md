# 2026-12-01 MIZ_10 詳細反省（自動・実購入なし）

- 公式着順：1-7-9-8-6（上位3頭 [1, 7, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1200／損益 500／PFS 171.4%
- 参照：{"revision": "MIZ_10.r2", "ticket_sha256": "0f8f7b048d5310a4da1fd6ccdd8908a58015b174ccef1572f09efee04d94175f", "frozen_at": "2026-12-01T16:10:02.604631+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 3530／損益 -2470／PFS 58.8%
- 参照：{"final_receipt_sha256": "b1e6947849c036f6a1c8e705269ee8f97b9b52861afe1c9c0ddb42a81bcf3533", "result_receipt_sha256": "9b4aaf680d117aa7e67ce21ab383d16e22c1aec60229f4cef7b2a0a876de6f7e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b0d3a8ab4fea6df75743642eefcc9e85b0968475cee613353103c29dec29825f", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3530, "pfs": 26.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T07:47:17.126672+00:00", "source_receipt_sha256": "ca9d2ad72317bcea26bb1b2668c10872aebbc04ceb9e65099a425e80c8981bde", "signed_final_at": "2026-12-01T07:47:28.156362+00:00", "delivered_ticket_sha256": "f537271d5a542327590f8ee55c7d99e1f1bec493eed118afd4f2c565692617ca", "settled_ticket_sha256": "b1e6947849c036f6a1c8e705269ee8f97b9b52861afe1c9c0ddb42a81bcf3533"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 7, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 58.8, "profit_loss": -2470, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 58.8, "tickets": 60, "payout": 3530} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d7a087d281c1decc`／Learning State `ec03b55b012f`</sub>
