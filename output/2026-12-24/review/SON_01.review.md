# 2026-12-24 SON_01 詳細反省（自動・実購入なし）

- 公式着順：6-2-10-3-7（上位3頭 [6, 2, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_01.r2", "ticket_sha256": "23470a7313f2b99b60454ca801a8bdc7604f1e9a17453fe5f6cb9b414b959aa6", "frozen_at": "2026-12-24T10:00:14.553357+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1850／損益 -1150／PFS 61.7%
- 参照：{"final_receipt_sha256": "2df4940c70840c1385683f627c3dd82e465a3bc8b7328e63ae0ec5500e8d1c84", "result_receipt_sha256": "6d96dd73c6133f3778b67142065f60c70021e5a205f97b74b7c436a3bf439246", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a0a52392b2d79b88cb7a5e0214fe1e4feb5506620402a2bed9aeaff2f0c51ed7", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 19020, "pfs": 144.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T01:03:37.626515+00:00", "source_receipt_sha256": "2e4fef151fc3274b367391b7361a7fed6d1fc5c6d2f05c76778c496e355bb14b", "signed_final_at": "2026-12-24T01:03:50.420137+00:00", "delivered_ticket_sha256": "163308163b3eee3bde4c4db360406d3ce03485bdbc783a213ae00e4a0f57079d", "settled_ticket_sha256": "2df4940c70840c1385683f627c3dd82e465a3bc8b7328e63ae0ec5500e8d1c84", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 2, "SRI-L": 3, "T3I-L": 3, "HPI-L": 4}, "ruled_neutral_share": 0.014} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 2, 10], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 61.7, "profit_loss": -1150, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 61.7, "tickets": 30, "payout": 1850} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `88dd443877eff19b`／Learning State `302e1d2e83b7`</sub>
