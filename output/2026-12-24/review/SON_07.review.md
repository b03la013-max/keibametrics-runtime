# 2026-12-24 SON_07 詳細反省（自動・実購入なし）

- 公式着順：7-5-3-8-4（上位3頭 [7, 5, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 340／損益 -360／PFS 48.6%
- 参照：{"revision": "SON_07.r2", "ticket_sha256": "16638c3cd66ef0b12b0e0cb34568833d21eff626c7512fa22693b9f0dce448db", "frozen_at": "2026-12-24T13:22:24.184222+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 7600／損益 4600／PFS 253.3%
- 参照：{"final_receipt_sha256": "5432170f3d911b838423a3cad9c2c2698ef5c03abd74e0b4ac9cca253683bb21", "result_receipt_sha256": "04c4ef81c6d32c26630e62b379dad43ec2da67f4ea9fd8940115cd0647ce5a3a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "251dc39226d722340ac505a932e48f6f2d1bb7cc82c7bc7cefa2ace0014cbfa2", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 7600, "pfs": 72.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T04:24:33.330305+00:00", "source_receipt_sha256": "c6b489aa190e6bfd4be23cc77e2279dd33e2e5b1e2f2e10af80cdb43105a54cb", "signed_final_at": "2026-12-24T04:24:44.952557+00:00", "delivered_ticket_sha256": "416c4d5bcdaccb62143beb9adbd72194ce1c63c5aaec4e1906a7115778772939", "settled_ticket_sha256": "5432170f3d911b838423a3cad9c2c2698ef5c03abd74e0b4ac9cca253683bb21", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 5, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 253.3, "profit_loss": 4600, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a3dc328411d2d474`／Learning State `d852fa86f8a2`</sub>
