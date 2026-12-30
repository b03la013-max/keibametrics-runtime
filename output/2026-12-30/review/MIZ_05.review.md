# 2026-12-30 MIZ_05 詳細反省（自動・実購入なし）

- 公式着順：9-5-11-4-12（上位3頭 [9, 5, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 180／損益 -520／PFS 25.7%
- 参照：{"revision": "MIZ_05.r2", "ticket_sha256": "a019eb50594931b4876a2ae43bd4080816d30e5758631c65f8f360b2037215ce", "frozen_at": "2026-12-30T12:12:20.418344+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 450／損益 -5550／PFS 7.5%
- 参照：{"final_receipt_sha256": "077040416464d89b64fcef127c39fa1bd491a4b863677621d804963b3fcd679f", "result_receipt_sha256": "7e4ac557da9dbf6d2fb2e3f63ffa61fa68791633875dc710677a47a6d2104c57", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0760fb03d722084939e2ecac18827078ae1c6841b98a62b6ea0440443ccf92f1", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 7550, "pfs": 48.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T03:15:08.100919+00:00", "source_receipt_sha256": "e87e5594b2e2c66ab4eb8dea4133a82f03f9dda1fec9ad9cdd7ea2faed56c314", "signed_final_at": "2026-12-30T03:15:17.096737+00:00", "delivered_ticket_sha256": "73ec4a23c30c7edadb2eeb5a6855061fa51cea116588a47392ee47fc798e4cd6", "settled_ticket_sha256": "077040416464d89b64fcef127c39fa1bd491a4b863677621d804963b3fcd679f", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 2, "SRI-L": 3, "T3I-L": 10, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 5, 11], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 7.5, "profit_loss": -5550, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 7.5, "tickets": 60, "payout": 450} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `045e1a58be23aa66`／Learning State `faf35ea85bec`</sub>
