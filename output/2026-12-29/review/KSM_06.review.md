# 2026-12-29 KSM_06 詳細反省（自動・実購入なし）

- 公式着順：5-8-3-2-6（上位3頭 [5, 8, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 880／損益 -720／PFS 55.0%
- 参照：{"revision": "KSM_06.r2", "ticket_sha256": "6ac8402bfdbd0bd3605775e1316388159527e7f7adc5c71b72dadb08e62e57b6", "frozen_at": "2026-12-29T12:47:08.893816+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 600／損益 -5400／PFS 10.0%
- 参照：{"final_receipt_sha256": "1c156c8e4f88cce227b58476f5d6f0fad04af3ca83f43e21fcccbe05697ce6eb", "result_receipt_sha256": "fda071f9c48081fad2819d3e1a59eef828aba3de3485a21c4b9d56adaa5fd2fc", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f6d5f882893187d96a4931e9b6e6f875c2579ff8caa74c76ca0e94d1843739af", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 600, "pfs": 5.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T03:51:19.386094+00:00", "source_receipt_sha256": "f23c5a9e8d61c336e35b73ce08e53c1b5dfceb51ef90c7bf550845687b54f4bc", "signed_final_at": "2026-12-29T03:51:32.677899+00:00", "delivered_ticket_sha256": "768216d335e251ad2625e6f84692bd5ba06a654535a5421a111a2bab5983c519", "settled_ticket_sha256": "1c156c8e4f88cce227b58476f5d6f0fad04af3ca83f43e21fcccbe05697ce6eb", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 3, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（アマンヘセル）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 8, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 10.0, "profit_loss": -5400, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 10.0, "tickets": 60, "payout": 600} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ef25039f7104c7f5`／Learning State `358518802255`</sub>
