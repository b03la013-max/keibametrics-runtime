# 2026-12-09 FNB_12 詳細反省（自動・実購入なし）

- 公式着順：5-3-8-2-4（上位3頭 [5, 3, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 8；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_12.r2", "ticket_sha256": "d77dd2cc63c0742eb7a19da5274586b7219e4812eebd200064695202fca67da6", "frozen_at": "2026-12-09T20:05:16.094440+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2930／損益 -3070／PFS 48.8%
- 参照：{"final_receipt_sha256": "aa457046f0ac84a0ec328dc39af667910f6264c43f49a4c29ec3026c874a9d36", "result_receipt_sha256": "46b704ecbe356f355d69518ac9e5d73e3a016a1492a87ca327508c40b6ff81ec", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7a96a0b6e9d7887779b36a23a0160e536eea31423f59cb1e8b7de9badd8e5d6f", "signed_final_ticket_count": 168, "signed_final_total_investment": 16800, "signed_final_settlement": {"invest": 16800, "refund": 0, "effective_invest": 16800, "payout": 43640, "pfs": 259.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T11:08:32.890115+00:00", "source_receipt_sha256": "8a459949b8bd424542e6dbb0d77ca5f10b17e50bffba6789605693f14f286977", "signed_final_at": "2026-12-09T11:08:48.034223+00:00", "delivered_ticket_sha256": "ea13d12e1241334887d6061d7aadf2d4f9cfb5c40e5d910672f4a34b156abeb4", "settled_ticket_sha256": "aa457046f0ac84a0ec328dc39af667910f6264c43f49a4c29ec3026c874a9d36"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 2, "HPI-L": 6}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 3, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 48.8, "profit_loss": -3070, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 48.8, "tickets": 60, "payout": 2930} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0e72b8bf45c1de38`／Learning State `06fc7a042a67`</sub>
