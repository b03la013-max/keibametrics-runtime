# 2026-12-15 KSM_06 詳細反省（自動・実購入なし）

- 公式着順：9-3-6-1-7（上位3頭 [9, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 400／損益 -300／PFS 57.1%
- 参照：{"revision": "KSM_06.r2", "ticket_sha256": "37b8d05aa66ca8f6ed532a7672ed147f96036593ec06331de0fe60e1ee95573c", "frozen_at": "2026-12-15T13:07:22.389441+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 260／損益 -2740／PFS 8.7%
- 参照：{"final_receipt_sha256": "8c388060f1cd8b68f69eaa42ab4e1ca935892f563bf65ae2fbc5e29b06dfff67", "result_receipt_sha256": "26810adc4cf6f03500c8f83e1049ca0693ed16c4b80912b7e449bcccea1ff1ea", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "08b78946c9e07629bd18b3971cfcc5b49c14566e35898f20bd2c9166f780de9f", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 930, "pfs": 8.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T04:09:35.099858+00:00", "source_receipt_sha256": "6e9ddf20124281f83724216c3180735c8c6f39eb9c373528a9b1107e82dc806e", "signed_final_at": "2026-12-15T04:09:47.163083+00:00", "delivered_ticket_sha256": "dc712dc361f676e567458f26f18390b88c53a1912fa63f60e22ea2589990e773", "settled_ticket_sha256": "8c388060f1cd8b68f69eaa42ab4e1ca935892f563bf65ae2fbc5e29b06dfff67"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [2]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 3, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 8.7, "profit_loss": -2740, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 8.7, "tickets": 30, "payout": 260} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c433a0050d258c03`／Learning State `442d2f315218`</sub>
