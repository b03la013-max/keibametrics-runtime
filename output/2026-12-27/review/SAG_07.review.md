# 2026-12-27 SAG_07 詳細反省（自動・実購入なし）

- 公式着順：6-2-1-4-5（上位3頭 [6, 2, 1]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 800／返還 0／払戻 470／損益 -330／PFS 58.8%
- 参照：{"revision": "SAG_07.r2", "ticket_sha256": "a007d0ecf7c1eef08412cc649090c333efca117707bec96e1bbb34121ec1772d", "frozen_at": "2026-12-27T18:08:30.470423+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2650／損益 -3350／PFS 44.2%
- 参照：{"final_receipt_sha256": "0501941966b6a9b75a6c6344f8911aafa164d389c4fac3fcad429a495f146c6f", "result_receipt_sha256": "af0deb3a345637dac2cc174d1b4c0ebe0196604b98495438fd33fd62616e5d2e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "89367a1b1e640b388ff4708a3f0b556d83baff3308eaf02a617b41fe942e2e8a", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 2650, "pfs": 25.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-27T09:20:30.237243+00:00", "source_receipt_sha256": "68e0b533838901856bc6b8f79e69e29639fc688b584742f1b0b6aab301ea8e6c", "signed_final_at": "2026-12-27T09:20:43.213239+00:00", "delivered_ticket_sha256": "e53256c4e4248b1e7900ffbe69f5ad8765ebef6487b437c48be4ca9840ecc48e", "settled_ticket_sha256": "0501941966b6a9b75a6c6344f8911aafa164d389c4fac3fcad429a495f146c6f", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 1, "T3I-L": 5, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 2, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 44.2, "profit_loss": -3350, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 44.2, "tickets": 60, "payout": 2650} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b02689fdc0daa459`／Learning State `fd5d6df0fa31`</sub>
