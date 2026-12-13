# 2026-12-13 SAG_03 詳細反省（自動・実購入なし）

- 公式着順：1-3-8-9-7（上位3頭 [1, 3, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 890／損益 190／PFS 127.1%
- 参照：{"revision": "SAG_03.r2", "ticket_sha256": "de026c5d714e2140053871d56814875832f23f9fa3bbd48f74f2fc7c99380118", "frozen_at": "2026-12-13T15:42:24.004006+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 2180／損益 -820／PFS 72.7%
- 参照：{"final_receipt_sha256": "9250360e549c2aeb429edaaa3a8dcf6b9b884c584d8fbc24fcba907c0fba0374", "result_receipt_sha256": "92cb280f8202ce5c199cc72b8bb32d4bec4b619543a61ed619b0b34f192e9ab6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b9b793a6df6860b5497815395a46998aa6670b034be098e2b63a76f6a95d1213", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2180, "pfs": 16.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T06:54:05.938473+00:00", "source_receipt_sha256": "533bfcdf5bb5d38891fd88c20e32173efa0c529ae0cab7f5ffed4ee11e06a80c", "signed_final_at": "2026-12-13T06:54:22.277140+00:00", "delivered_ticket_sha256": "b94beb5eedabdb88a8369ef0949ba08ebfad71e54d9f3e2eb56e649591b3974d", "settled_ticket_sha256": "9250360e549c2aeb429edaaa3a8dcf6b9b884c584d8fbc24fcba907c0fba0374"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 3, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 72.7, "profit_loss": -820, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 72.7, "tickets": 30, "payout": 2180} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `154ccb87c325afbe`／Learning State `afe4a9b5d0f9`</sub>
