# 2026-12-08 KNZ_04 詳細反省（自動・実購入なし）

- 公式着順：4-3-6-1-5（上位3頭 [4, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1530／損益 -70／PFS 95.6%
- 参照：{"revision": "KNZ_04.r2", "ticket_sha256": "98b67e2a9310e5e7ace80c3471735d4b4fe59b0e0da8616757cadb4876c526fb", "frozen_at": "2026-12-08T15:38:07.777241+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1530／損益 -4470／PFS 25.5%
- 参照：{"final_receipt_sha256": "da4817fe44613103fcade28c06b478221087e6440f82b00ca2a9f32d6a9e9b91", "result_receipt_sha256": "ee06a82ffa044b3b43674da48e32b694177622f933dce891f676ad13f7edd320", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "77bbd4ba794d77d5d4d09799c7c11c5c0a9d251f8a1357b08546244b33e70b84", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 1530, "pfs": 14.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T06:40:14.646791+00:00", "source_receipt_sha256": "fed9914f874ff088be52bf786158c0d9902fda0d785bf07c59b88b934833040c", "signed_final_at": "2026-12-08T06:40:25.779741+00:00", "delivered_ticket_sha256": "e42fd2a1d760268464eae6c56946dd532cf22807ac198eb7a2d2f169d0d630ab", "settled_ticket_sha256": "da4817fe44613103fcade28c06b478221087e6440f82b00ca2a9f32d6a9e9b91"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 3, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 25.5, "profit_loss": -4470, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 25.5, "tickets": 60, "payout": 1530} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `32007269be706e92`／Learning State `fb6a797c043f`</sub>
