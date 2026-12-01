# 2026-12-01 KNZ_09 詳細反省（自動・実購入なし）

- 公式着順：5-3-7-1-11（上位3頭 [5, 3, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 590／損益 -110／PFS 84.3%
- 参照：{"revision": "KNZ_09.r2", "ticket_sha256": "9082448fda6c7fc30bad64b7506df60cfce9b996e3382d6dd601e5d38c9e36b5", "frozen_at": "2026-12-01T18:05:17.297816+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2040／損益 -3960／PFS 34.0%
- 参照：{"final_receipt_sha256": "d02ef6a7f60a1c34a4d413a154bde3fbc1cb4924a3a3fc33edd1b45d84056870", "result_receipt_sha256": "a47470e1f07492f8bf5e4862e644afcdf2df4c9476945b969541d5a330071925", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fc4e2b815497ccd61c8d75764719b315ce46fb7fec1bed943fba0157d2318c0c", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2040, "pfs": 14.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T09:42:07.880617+00:00", "source_receipt_sha256": "2701abd607db206082cea14c06b79a004badc5f09c89d249614e93c45735cd18", "signed_final_at": "2026-12-01T09:42:20.032642+00:00", "delivered_ticket_sha256": "405223ee63320e11864fc9e2b17e79c23c7d7fc4c8f49f6fe72a64cda4dfa29f", "settled_ticket_sha256": "d02ef6a7f60a1c34a4d413a154bde3fbc1cb4924a3a3fc33edd1b45d84056870"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 3, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 34.0, "profit_loss": -3960, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 34.0, "tickets": 60, "payout": 2040} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8358beff20b0c888`／Learning State `528a69eed1b8`</sub>
