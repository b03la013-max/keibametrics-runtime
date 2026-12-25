# 2026-12-25 URW_02 詳細反省（自動・実購入なし）

- 公式着順：1-3-8-2-5（上位3頭 [1, 3, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 850／損益 150／PFS 121.4%
- 参照：{"revision": "URW_02.r2", "ticket_sha256": "b4993e78ef993d0fa9119ab82d233064da194d065622eb2f5d51f7f2a8979a00", "frozen_at": "2026-12-25T11:57:22.709036+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 400／損益 -2600／PFS 13.3%
- 参照：{"final_receipt_sha256": "f53b04262a7b3ba536a313025f9a83b803d1347620390e3ca844d283d6d1ecd6", "result_receipt_sha256": "87ee0f5e019eb1fe8f23c86eb6f69409ec928474b7b1fdbe7e51301ef4763116", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2ab75f914b5c53abf98b2d337e7b94268504d54dc58db0727fe16eeb8af62c1b", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1870, "pfs": 14.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T02:58:08.735519+00:00", "source_receipt_sha256": "a0aeee8e86e4f16d25a05c5c5812bea0ac7805d857ba6cdadf47781b779f4626", "signed_final_at": "2026-12-25T02:58:21.195174+00:00", "delivered_ticket_sha256": "c8c4b99137c0e4de67254e59dd42b9eecd69e5a1233e510393a4ce776987484f", "settled_ticket_sha256": "f53b04262a7b3ba536a313025f9a83b803d1347620390e3ca844d283d6d1ecd6", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [10]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 3, "T3I-L": 6, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 3, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 13.3, "profit_loss": -2600, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.3, "tickets": 30, "payout": 400} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e5e073beee0c0f1c`／Learning State `76f4c345de46`</sub>
