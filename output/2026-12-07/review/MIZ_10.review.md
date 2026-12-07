# 2026-12-07 MIZ_10 詳細反省（自動・実購入なし）

- 公式着順：6-10-12-11-3（上位3頭 [6, 10, 12]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 8／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 240／損益 -460／PFS 34.3%
- 参照：{"revision": "MIZ_10.r2", "ticket_sha256": "ea5a74e3f4123d4cb6023ade43faaa6ba7828e5848ca484a3b686abe9d97b4e3", "frozen_at": "2026-12-07T15:13:27.242499+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 11／2着 1／3着 6；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 4240／損益 -1760／PFS 70.7%
- 参照：{"final_receipt_sha256": "9e984835723b6582c18aa27e69ef9d60c4d57769453f4992d6df7f2cc8002cf1", "result_receipt_sha256": "0b0e1a0ccbab1f6e9099c451b193409777bcf1e53ce55259ffff9b8436228892", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "154bc659c3194cb441fc702772c94c123ad023e241857e69c4f5acbdfe566b88", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 2700, "pfs": 17.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T06:16:29.494718+00:00", "source_receipt_sha256": "a1cc3a1c7f345d04df90696d38ebd209036f8ff92111f8d6c36094be28840a9d", "signed_final_at": "2026-12-07T06:16:42.371938+00:00", "delivered_ticket_sha256": "9698600e90e5cb9fa308389e5443d7c7f9451e797350023a93a479f8a3796891", "settled_ticket_sha256": "9e984835723b6582c18aa27e69ef9d60c4d57769453f4992d6df7f2cc8002cf1"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 8, "TPI-L": 7, "SRI-L": 6, "T3I-L": 11, "HPI-L": 11}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 11, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 12], "rescues": [], "supports": ["P2_ROLE_CONFIRMED"], "misses":  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 70.7, "profit_loss": -1760, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 11, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 70.7, "tickets": 60, "payout": 4240} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `985a03d002614d6a`／Learning State `5c17864a081a`</sub>
