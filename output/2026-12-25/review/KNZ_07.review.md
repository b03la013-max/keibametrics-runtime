# 2026-12-25 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：5-7-3-8-2（上位3頭 [5, 7, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 580／損益 -120／PFS 82.9%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "3baf31c2ef899b97d90651a7d6e991548df57903776c133dd923d9ba514d3d41", "frozen_at": "2026-12-25T14:57:07.970849+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 580／損益 -2420／PFS 19.3%
- 参照：{"final_receipt_sha256": "bad50a3fdb928d1ec45162180e72605b9529bf2d79920de69326b622f03dba6f", "result_receipt_sha256": "18de59e0dc4f8e834422f3734fd660b5cac6afbaf47e788ccb2b29faa70177d7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fb517af410ace023f2aea019f34763ae73a48c4a8fa4753fb1060d096a3793a5", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1930, "pfs": 14.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T06:00:17.755571+00:00", "source_receipt_sha256": "ca340fa631984a0dac0f49e36e6c2d4d2933fa462c72733004982f92a661aad8", "signed_final_at": "2026-12-25T06:00:30.521229+00:00", "delivered_ticket_sha256": "55bef5e3095b574a02fbe9d5eb7a5431ffdd3ee731bb3d52d02e5851f7dbb371", "settled_ticket_sha256": "bad50a3fdb928d1ec45162180e72605b9529bf2d79920de69326b622f03dba6f", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（メイショウオオミネ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 7, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": false, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 19.3, "profit_loss": -2420, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | {"status": "PASS", "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": true, "ordered_exact_ticket_coverag | >=30 races: MEC ordered-pair coverage already complete when roles hit | audit MEC coverage on frozen FINALs where W/P2 hit | ordered-pair conversion rate |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 19.3, "tickets": 30, "payout": 580} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `22da711dc68cf72a`／Learning State `f4d376a63e65`</sub>
