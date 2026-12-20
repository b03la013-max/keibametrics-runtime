# 2026-12-20 MIZ_12 詳細反省（自動・実購入なし）

- 公式着順：3-6-11-4-12（上位3頭 [3, 6, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2390／損益 1690／PFS 341.4%
- 参照：{"revision": "MIZ_12.r2", "ticket_sha256": "033780828d99205d88843f79ff73b1fdb18d983a8f28fdb1a56b5420f58d40e5", "frozen_at": "2026-12-20T16:19:07.359399+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5270／損益 -730／PFS 87.8%
- 参照：{"final_receipt_sha256": "325ce4ea4d43ee5080e51b711d2fc337d91cd6fdf6ffd6909149982be6c995ab", "result_receipt_sha256": "e1fd81a7e3d8315a225e5430d07f469612eed898a6715a6b94f45203c69bcf96", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4075046869699cd7cae11244eabc87fbaa502980d7b54eaf3bfd85df5cc69ad0", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 5270, "pfs": 33.8}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T07:52:31.289474+00:00", "source_receipt_sha256": "f8250112fb9c2889d929196a163e7f2e1fb87c3337f19f0e1a27b1bac87cfdb7", "signed_final_at": "2026-12-20T07:52:48.412100+00:00", "delivered_ticket_sha256": "03ff917b0a26bf85a87d4b70842509a3cb23e8d030eb3054f2498b2b65e94326", "settled_ticket_sha256": "325ce4ea4d43ee5080e51b711d2fc337d91cd6fdf6ffd6909149982be6c995ab"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 6, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 87.8, "profit_loss": -730, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 87.8, "tickets": 60, "payout": 5270} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2f122f0fbac540fb`／Learning State `cda074119a78`</sub>
