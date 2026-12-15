# 2026-12-15 KAW_11 詳細反省（自動・実購入なし）

- 公式着順：12-1-11-9-5（上位3頭 [12, 1, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 1／2着 8／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_11.r2", "ticket_sha256": "91abda97efe7beb28dbd6692583bd6d07ebfadee0cffe18251fac6a65a307c4e", "frozen_at": "2026-12-15T19:32:08.454295+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 10／3着 1；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "3a5f9caefa9ac604b89329d50afac37e735b879a1113612a6c2d0c22f83d98ff", "result_receipt_sha256": "34106c92dcf0b8b2281b44655770c9fe8fa6a0cc882f5c1cd57c5a2964b4e0d2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4104a10b3426e6fa4e2c980cc6b4d75c1fdc7d09218d4f84d320d9dad972bd34", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 1260, "pfs": 7.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T10:36:33.152889+00:00", "source_receipt_sha256": "55ffceecc006cbd27bdd64beb8f972472d85c34e04f1a6bfb65be87d1eab4016", "signed_final_at": "2026-12-15T10:36:49.584176+00:00", "delivered_ticket_sha256": "6c5fe256ebdbd16d25d05abcd39f1c2c7916ca66e82bf71dd0d47abda765c201", "settled_ticket_sha256": "3a5f9caefa9ac604b89329d50afac37e735b879a1113612a6c2d0c22f83d98ff"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 2, "T3I-L": 8, "HPI-L": 4}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 2, "second_pre_rank": 10, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 1, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROL |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 10} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f9e7e1f5e7de6890`／Learning State `b34726eff0d8`</sub>
