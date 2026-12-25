# 2026-12-25 URW_08 詳細反省（自動・実購入なし）

- 公式着順：6-5-3-7-1（上位3頭 [6, 5, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 910／損益 110／PFS 113.8%
- 参照：{"revision": "URW_08.r2", "ticket_sha256": "191695f0f9f4133bb5de7e97588b4eb59c11ab6fa7683516456ce7d851a1bb5a", "frozen_at": "2026-12-25T15:07:23.344532+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1290／損益 -1710／PFS 43.0%
- 参照：{"final_receipt_sha256": "77f2ba842d74f7528be16a0909063ec4e863884edaf3f53e3245a18c0f9aa280", "result_receipt_sha256": "0e4613a22c30c6080ce1082a436f93c0cd7c5fffd6e44a8f08aa6b6440f3682d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "dd7a9d29f32e24008e95cef6f9d190aa8fd26bec44b3314c6e85a1b7a8f69cc7", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1290, "pfs": 14.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T06:09:32.146309+00:00", "source_receipt_sha256": "3e91d779d03b3918b1d67783da8a43437cc185274db9eb75ebc9c624ef32ced4", "signed_final_at": "2026-12-25T06:09:42.577350+00:00", "delivered_ticket_sha256": "86844ddb33223c4192e6e7d001ae0c171eb921db1ca5f2963e6e2834bb931378", "settled_ticket_sha256": "77f2ba842d74f7528be16a0909063ec4e863884edaf3f53e3245a18c0f9aa280", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.074} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 43.0, "profit_loss": -1710, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 43.0, "tickets": 30, "payout": 1290} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `56bd96c4799cbc3f`／Learning State `a47610a96adf`</sub>
