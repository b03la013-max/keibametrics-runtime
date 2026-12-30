# 2026-12-30 SON_08 詳細反省（自動・実購入なし）

- 公式着順：9-1-10-8-5（上位3頭 [9, 1, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 1／2着 10／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 250／損益 -450／PFS 35.7%
- 参照：{"revision": "SON_08.r2", "ticket_sha256": "2a9e73d25e5dbddd6d8fa29c734a30c1ac14f427ee441139bf70e55afbc7a7c0", "frozen_at": "2026-12-30T13:37:19.031135+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 10／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "fb8c21ba1473c0efe661bdc9f8e137dc343b9be05daaf4c38a91a0218efe898b", "result_receipt_sha256": "3c9920c87fcd1cff5d67a6e6a9986c68e5a12edb001e60837a57120e512488d5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f90ac6247d07eb9b4be253def7340ffc768c6b624559c6fd5a8709e65d80ed7d", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3220, "pfs": 24.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T04:39:35.822086+00:00", "source_receipt_sha256": "68e64c56bdc5a4796b109ce20d377c6f6b8a9319a5a4044625a4e1283d997234", "signed_final_at": "2026-12-30T04:39:43.337901+00:00", "delivered_ticket_sha256": "044ddd129f3012ebbb5e30a1ea04f76ee38963ddae41728ff23c7d5c35036ae9", "settled_ticket_sha256": "fb8c21ba1473c0efe661bdc9f8e137dc343b9be05daaf4c38a91a0218efe898b", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 1, "second_pre_rank": 10, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 1, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 10} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2f9c13c45d52d225`／Learning State `f87d6fe32b8c`</sub>
