# 2026-12-13 SAG_02 詳細反省（自動・実購入なし）

- 公式着順：1-2-9-4-5（上位3頭 [1, 2, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 5／2着 1／3着 9；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_02.r2", "ticket_sha256": "6033bd7b3e59c7df1694e72e9f98f732c9ed0f2a2239af1273ee6d1d42948227", "frozen_at": "2026-12-13T15:07:24.844588+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 2950／損益 -50／PFS 98.3%
- 参照：{"final_receipt_sha256": "d4c98a65900b7ff9405ddd7017a8ef7ef091bd1068d923527b6584f1d2108708", "result_receipt_sha256": "acb686ea516caf65515ffdf537f05afc423962dca6f2466188f4fef1f278a92a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e49799fdbcc25a8aafa5029af14b340d2bdd7c1e77b76ab218f639c601b4124b", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 28790, "pfs": 239.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T06:12:35.615303+00:00", "source_receipt_sha256": "7e4222817acbdba8f1f1d03849bf5616768440269a0231480ac2d5679046faee", "signed_final_at": "2026-12-13T06:12:47.951248+00:00", "delivered_ticket_sha256": "0c3341fd967d221f6f7645d1d37f65b11e2079efb1c74729bc683132609d3f1a", "settled_ticket_sha256": "d4c98a65900b7ff9405ddd7017a8ef7ef091bd1068d923527b6584f1d2108708"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 3, "T3I-L": 1, "HPI-L": 5}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ヘルエッジロード）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 2, 9], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAIR |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 98.3, "profit_loss": -50, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 98.3, "tickets": 30, "payout": 2950} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `89170005a4d32ae1`／Learning State `37f6e7da65b7`</sub>
