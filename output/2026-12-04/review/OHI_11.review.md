# 2026-12-04 OHI_11 詳細反省（自動・実購入なし）

- 公式着順：14-1-9-12-10（上位3頭 [14, 1, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 5／2着 1／3着 9；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "OHI_11.r2", "ticket_sha256": "fe9331e97932aba427941a81a1ff1bf6a6ce878b5a1265054adcc19c1e1dfd04", "frozen_at": "2026-12-04T19:26:16.661365+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1890／損益 -4110／PFS 31.5%
- 参照：{"final_receipt_sha256": "e1c0959332a487051896c8361bed426554faedd6ac1c986899abb99226a243b8", "result_receipt_sha256": "09ef3a04773f0a272bd6e2f12213b61b58558132e3bb4fef34fcb59b11ec12d1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f4b3d4b0efee829afeb2e8ee1be3bcaf3d06596efe2755f07d0cf417472590ef", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 23300, "pfs": 129.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-04T10:30:26.570221+00:00", "source_receipt_sha256": "d53115f37b5dfa63ff2ae991ba28f29b5dce137216a913ff98d5496b49af276e", "signed_final_at": "2026-12-04T10:30:41.459242+00:00", "delivered_ticket_sha256": "514d32a422855da984660fb78b286ab95f666149d929ec1af805eb2160baf336", "settled_ticket_sha256": "e1c0959332a487051896c8361bed426554faedd6ac1c986899abb99226a243b8"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [14, 1, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 31.5, "profit_loss": -4110, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 31.5, "tickets": 60, "payout": 1890} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `771153eb56a46ac3`／Learning State `26811ec42865`</sub>
