# 2026-11-29 MIZ_10 詳細反省（自動・実購入なし）

- 公式着順：3-10-9-1-5（上位3頭 [3, 10, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 160／損益 -540／PFS 22.9%
- 参照：{"revision": "MIZ_10.r2", "ticket_sha256": "ed0748dd8698240995b0f20e4daf9128f74c1cdf72f789d00635efd78afa0ad6", "frozen_at": "2026-11-29T16:10:19.406618+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1030／損益 -4970／PFS 17.2%
- 参照：{"final_receipt_sha256": "5d0378379576ccd3020f0a9356c21d8fd10153014107e3b4d96ef64c2b449d8f", "result_receipt_sha256": "9de128697de9cc5e25c49773cb0a1ad37122bad2d16091f8c0f2b2b358044af7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c93a375f55aa83cd54d0b2737fe3a9a907c8f6a9497e0ffce28bc6cb3b724f55", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 1030, "pfs": 6.6}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T07:47:15.002807+00:00", "source_receipt_sha256": "364c55fc900534f098391fca89e52eaa46ff9bdd71b4e0f8ac2121878489a589", "signed_final_at": "2026-11-29T07:47:28.388519+00:00", "delivered_ticket_sha256": "588e12c4eeac3cdd9ff8fc7af54618372ed0ba59ad5b7783d72d2f39e03784b4", "settled_ticket_sha256": "5d0378379576ccd3020f0a9356c21d8fd10153014107e3b4d96ef64c2b449d8f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 10, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 17.2, "profit_loss": -4970, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 17.2, "tickets": 60, "payout": 1030} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `72bcde6035fab8d2`／Learning State `8e7064807ef9`</sub>
