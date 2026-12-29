# 2026-12-29 MIZ_11 詳細反省（自動・実購入なし）

- 公式着順：6-7-5-9-12（上位3頭 [6, 7, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1410／損益 -190／PFS 88.1%
- 参照：{"revision": "MIZ_11.r2", "ticket_sha256": "b620e85a58c75066fe84561061ca66ac8e95e7e849a36e45f3aea79b3d398b93", "frozen_at": "2026-12-29T15:58:53.764983+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1090／損益 -4910／PFS 18.2%
- 参照：{"final_receipt_sha256": "9c64e9a6923a9fe59ad1e46141fbe62538cdbf64e28fa4eed6146a7cb12b7440", "result_receipt_sha256": "666af8f4fffd6e1b58c3d520343ebf365b9bf2387e43085fbe088713e9ef4c56", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3103bab044b4f9583a69f34859fc4a8ff71174d18437f9ddb70c69ad05a68120", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 1090, "pfs": 7.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T07:04:56.702064+00:00", "source_receipt_sha256": "1557e51b9cae6946d2b7346e9211a6bf3aa6ee1c5500df5891c512f1cd240aac", "signed_final_at": "2026-12-29T07:05:09.846646+00:00", "delivered_ticket_sha256": "2b71abefa4f439059be7ce310a19a2404bebcace48c0948ff5ecacfa67d29472", "settled_ticket_sha256": "9c64e9a6923a9fe59ad1e46141fbe62538cdbf64e28fa4eed6146a7cb12b7440", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 7, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 18.2, "profit_loss": -4910, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 18.2, "tickets": 60, "payout": 1090} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1d68d84a285aec9b`／Learning State `36e32eb76256`</sub>
