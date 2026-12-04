# 2026-12-04 SON_04 詳細反省（自動・実購入なし）

- 公式着順：5-10-3-4-8（上位3頭 [5, 10, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 320／損益 -380／PFS 45.7%
- 参照：{"revision": "SON_04.r2", "ticket_sha256": "7259ece6accb3e385fe2f4b45cf67a787f8dc1074b3c3f1587dd04a9f1774536", "frozen_at": "2026-12-04T11:25:03.501623+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 630／損益 -5370／PFS 10.5%
- 参照：{"final_receipt_sha256": "d0c317e12910f09b5ba30f6f7aedda574b2930cbe2cd68ebac1ddbd7795de240", "result_receipt_sha256": "0ea71a814e7f91b770e9b7d02ba173f2788ff1554156a37b4390916d93cfa5c5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7544107539c8d4f586c20f6697c6e183032455ef0b6a47fa2005ed56a3527a13", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1620, "pfs": 12.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T03:00:07.892742+00:00", "source_receipt_sha256": "7e987ee76533a2dfddee646de1189984841527b416318ace5c1803e1d6ff2b0d", "signed_final_at": "2026-12-04T03:00:19.444632+00:00", "delivered_ticket_sha256": "e570cb8e73fb41b8faf6f4ca250933a77fe44e245931a3ddf54e03fcce6ed28d", "settled_ticket_sha256": "d0c317e12910f09b5ba30f6f7aedda574b2930cbe2cd68ebac1ddbd7795de240"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 4, "SRI-L": 3, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（メイショウウナバラ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 10, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 10.5, "profit_loss": -5370, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 10.5, "tickets": 60, "payout": 630} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `303ff510a43b58ac`／Learning State `d3d2cb2c339f`</sub>
