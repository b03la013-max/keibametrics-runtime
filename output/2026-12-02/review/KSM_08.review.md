# 2026-12-02 KSM_08 詳細反省（自動・実購入なし）

- 公式着順：1-5-6-4-8（上位3頭 [1, 5, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 4／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 850／損益 150／PFS 121.4%
- 参照：{"revision": "KSM_08.r2", "ticket_sha256": "aa0fe6ea82e2ae7356680e878075ce02c30e07bdc3bdcc8cf428773926071b97", "frozen_at": "2026-12-02T13:15:09.077855+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2850／損益 -3150／PFS 47.5%
- 参照：{"final_receipt_sha256": "e572249b84fa5ac9f80483bd3cb2435884d299ef307138f74e97eb739cfab0a9", "result_receipt_sha256": "885b68a612f42ce25a7837303e2562ef3b4107afceff3e0520fffc0d64902350", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d3947d4d9c65200ad52388e81b8583b39524462d446dc48bf624a8a57b90ecbf", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2850, "pfs": 21.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-02T04:16:34.835956+00:00", "source_receipt_sha256": "201bb3b3866f27825a651bed79b061c98f4c53032e34f745481e27508fd77d89", "signed_final_at": "2026-12-02T04:16:46.107850+00:00", "delivered_ticket_sha256": "3866a6f44cdd3a61b91f539fe75270d067fb5c23b4a4f05842240185ba024b60", "settled_ticket_sha256": "e572249b84fa5ac9f80483bd3cb2435884d299ef307138f74e97eb739cfab0a9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 5, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 47.5, "profit_loss": -3150, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 47.5, "tickets": 60, "payout": 2850} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `96095c9f4e99ef09`／Learning State `47cc8ecfb8eb`</sub>
