# 2026-12-15 KAW_05 詳細反省（自動・実購入なし）

- 公式着順：8-5-11-9-6（上位3頭 [8, 5, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 160／損益 -540／PFS 22.9%
- 参照：{"revision": "KAW_05.r2", "ticket_sha256": "3dc8d52830c01ed221ee47102e6592a847eeb0a73c9527ceda732b57dc175bfb", "frozen_at": "2026-12-15T16:22:27.217750+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1360／損益 -1640／PFS 45.3%
- 参照：{"final_receipt_sha256": "557f5e1115caeaa33d9248e7ee187a9e5e607df5e40672498d2224c9c96ed2d6", "result_receipt_sha256": "f30f333a09f9e1975cc6a5a115ec4da87a827bb07d7a42542c7e5a9ecef5ef59", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "18a4cbb8e83d3c7687a39871d791293d1f00a4e1d7f55c3cb604bf2cce4dff3f", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 1360, "pfs": 9.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T07:24:35.612082+00:00", "source_receipt_sha256": "51194aca11168532ed69e9e659d5f0dfedb700ef818be4a974f568389f8e422e", "signed_final_at": "2026-12-15T07:24:49.340917+00:00", "delivered_ticket_sha256": "b0c87ad728931b52e00c1aeec517b4d170187cec7932f8e3b81ab3a98bd3604e", "settled_ticket_sha256": "557f5e1115caeaa33d9248e7ee187a9e5e607df5e40672498d2224c9c96ed2d6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [3]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 5, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 45.3, "profit_loss": -1640, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 45.3, "tickets": 30, "payout": 1360} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bd3f8ecfba84b442`／Learning State `8c2b93b95528`</sub>
