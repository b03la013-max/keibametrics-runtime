# 2026-12-14 MIZ_07 詳細反省（自動・実購入なし）

- 公式着順：5-2-8-4-3（上位3頭 [5, 2, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 4020／損益 2420／PFS 251.2%
- 参照：{"revision": "MIZ_07.r2", "ticket_sha256": "af403cee5e844cc836d4f007c401e89bb1d00d763082e42d685c0aa70fcf3074", "frozen_at": "2026-12-14T13:17:21.658103+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1430／損益 -1570／PFS 47.7%
- 参照：{"final_receipt_sha256": "f97508fc6cf871de50f42843380d214289aa13643e82100db446ffd861789d27", "result_receipt_sha256": "6ca738ab5e8a3a949b0ae14bc518f0eaa1fc46289c3ce13f75f8c71792383162", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f30200edc7fecf91e72f0a40de3080364aecfed690e89eb4a434fdd3cd577c9a", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 7880, "pfs": 75.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T04:23:54.152318+00:00", "source_receipt_sha256": "f5a54f88c4130982105cda39253decd7726ba2f327c4b318cbe6b134eaf356f9", "signed_final_at": "2026-12-14T04:24:05.341615+00:00", "delivered_ticket_sha256": "4d42079f724c48161104b9ed606f2f1b44f35bbcd02893d0debfb095d32a2943", "settled_ticket_sha256": "f97508fc6cf871de50f42843380d214289aa13643e82100db446ffd861789d27"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 2, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 47.7, "profit_loss": -1570, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 47.7, "tickets": 30, "payout": 1430} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `6001148a3e184cd8`／Learning State `719e7692ec8b`</sub>
