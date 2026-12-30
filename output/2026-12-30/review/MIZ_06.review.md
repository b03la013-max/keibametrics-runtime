# 2026-12-30 MIZ_06 詳細反省（自動・実購入なし）

- 公式着順：6-5-4-3-9（上位3頭 [6, 5, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 6／2着 2／3着 3；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_06.r2", "ticket_sha256": "4a65cbe45a30f778e53c706b3c528c76f331da6e32310c92eb2a438ee4b88786", "frozen_at": "2026-12-30T12:48:21.379150+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4360／損益 -1640／PFS 72.7%
- 参照：{"final_receipt_sha256": "7858f6e0ee7459ff7e0be6f1bdc1bc06a3419ac93f4baf00de6f6b399e8629f7", "result_receipt_sha256": "e09460ca225e78aa6c32891a5f1c40a3e763cc100c031f7cce70013877183451", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "10f31aa2aede7f2150a26aecb5fc8dbc1509f9d743f3b4c44203dd2ed974ab90", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 12030, "pfs": 91.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T03:54:24.298559+00:00", "source_receipt_sha256": "1a2b2da3468c4720adc5c604a4979b22e2c98d842b0fceae5465061d193f5fa3", "signed_final_at": "2026-12-30T03:54:31.936606+00:00", "delivered_ticket_sha256": "a29cee895a365f904660ea8c248a3491cb71768cdbf83dc18fb28d7c05811eb0", "settled_ticket_sha256": "7858f6e0ee7459ff7e0be6f1bdc1bc06a3419ac93f4baf00de6f6b399e8629f7", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 4, "SRI-L": 2, "T3I-L": 2, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ヤマニンラリアンス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 72.7, "profit_loss": -1640, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 72.7, "tickets": 60, "payout": 4360} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1a7860b462f32ba0`／Learning State `33316db47b7c`</sub>
