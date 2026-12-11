# 2026-12-11 KNZ_02 詳細反省（自動・実購入なし）

- 公式着順：5-4-2-7-3（上位3頭 [5, 4, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 830／損益 -770／PFS 51.9%
- 参照：{"revision": "KNZ_02.r2", "ticket_sha256": "e30817b4c6483c89c39ee5315fab3aba88ccf29ecfb456034f2e16d3bcc8b052", "frozen_at": "2026-12-11T14:36:01.987366+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 410／損益 -2590／PFS 13.7%
- 参照：{"final_receipt_sha256": "2de30a1a1e68b684efc0a39a389a9487f7d693461e70ac487bd9c0f7b3e81609", "result_receipt_sha256": "33484499d6c7768d08915b8c685f4e027f9de63368555461cd17531cec1cbbc2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b0cdd25f5beee428cb16e7436170993b96fa3f0b91c001a837591e57520258ae", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1570, "pfs": 17.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T05:37:33.651368+00:00", "source_receipt_sha256": "40553a8ffbaf85b7160d96bf11dd8aebd0fe9bb276cbe729ce538b0ecbcc52d0", "signed_final_at": "2026-12-11T05:37:44.056567+00:00", "delivered_ticket_sha256": "e0b53e34fc9fd34044b885193743bb2a878accf9bf04ae9ccae9a0d1cc8ff691", "settled_ticket_sha256": "2de30a1a1e68b684efc0a39a389a9487f7d693461e70ac487bd9c0f7b3e81609"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（イリノセラビア）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 4, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 13.7, "profit_loss": -2590, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.7, "tickets": 30, "payout": 410} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `90e54a06d6316652`／Learning State `d3bda4474421`</sub>
