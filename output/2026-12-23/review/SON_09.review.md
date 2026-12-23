# 2026-12-23 SON_09 詳細反省（自動・実購入なし）

- 公式着順：5-1-7-3-2（上位3頭 [5, 1, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1030／損益 330／PFS 147.1%
- 参照：{"revision": "SON_09.r2", "ticket_sha256": "e067e26b552bb72ba908a0f6cd137d040dee75ee76e006d731c59c40bc99aaaa", "frozen_at": "2026-12-23T14:22:20.164103+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 2000／損益 -1000／PFS 66.7%
- 参照：{"final_receipt_sha256": "5b3d0717a82219a9b585520530217894ae2809022e6102bb3d8ff73673da3df9", "result_receipt_sha256": "7101c8178e52f76868cb0c26111b38a73e71b0d6425683a2a65bcdb024450add", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b04a81a38d4599fbc6e45bf526f995e728889cb480e8360ba59b96c9af093394", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 2000, "pfs": 16.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T05:24:08.174216+00:00", "source_receipt_sha256": "7b216962b5e14bfd77b2dcf8970eb512b80233022a654a7fa90e234a84744da4", "signed_final_at": "2026-12-23T05:24:15.740944+00:00", "delivered_ticket_sha256": "da32e89c43038bfffae4a0ff187a481f3bd5ed128d6b77140e7aa8e4f4c813c1", "settled_ticket_sha256": "5b3d0717a82219a9b585520530217894ae2809022e6102bb3d8ff73673da3df9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.034} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 1, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 66.7, "profit_loss": -1000, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 66.7, "tickets": 30, "payout": 2000} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1eee6ec673cc1612`／Learning State `2f43dd49e4e1`</sub>
