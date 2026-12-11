# 2026-12-11 NGY_02 詳細反省（自動・実購入なし）

- 公式着順：6-10-9-2-1（上位3頭 [6, 10, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 130／損益 -570／PFS 18.6%
- 参照：{"revision": "NGY_02.r2", "ticket_sha256": "e4e3ba46f188c28c8a54a34cea30c18b3b11bb1d9ae8618037f2a8c2bf601fa3", "frozen_at": "2026-12-11T12:10:16.569709+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1680／損益 -1320／PFS 56.0%
- 参照：{"final_receipt_sha256": "5e8a246007525ceaf6d4e46a3b8b616bfbea26daa051006432b17688e2276b77", "result_receipt_sha256": "e5d1354aa104990ec829a49ca3146b302f064b18aa4e0fc93192df47bc50b8c6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "feceb67f4b78499466e85277f9e26b039363ff53e40057cb7ff682cb06e1f09d", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 1500, "effective_invest": 12900, "payout": 1680, "pfs": 13.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T03:11:48.299082+00:00", "source_receipt_sha256": "2dfa2eb2f109d1ff7ac1f2dc974ef4cb6de26c071974942c18a5e08c4bf46016", "signed_final_at": "2026-12-11T03:12:00.811007+00:00", "delivered_ticket_sha256": "72794e0c9902e1124657b6a04f0e86f8ecef5bd3d2460ba6d5e1f17797d52f62", "settled_ticket_sha256": "5e8a246007525ceaf6d4e46a3b8b616bfbea26daa051006432b17688e2276b77"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.075} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 56.0, "profit_loss": -1320, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 56.0, "tickets": 30, "payout": 1680} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `74336f688a4498be`／Learning State `cedbeefa959d`</sub>
