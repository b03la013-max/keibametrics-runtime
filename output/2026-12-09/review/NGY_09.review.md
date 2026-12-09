# 2026-12-09 NGY_09 詳細反省（自動・実購入なし）

- 公式着順：5-8-7-2-9（上位3頭 [5, 8, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 7；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_09.r2", "ticket_sha256": "a60b9859989542f3a256336e37a294733adc6c710a0d0b863b23e6748f2180e7", "frozen_at": "2026-12-09T17:50:17.733370+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 780／損益 -5220／PFS 13.0%
- 参照：{"final_receipt_sha256": "d67f262cd74de1045c5905ab72ba01c4cdd90d89004a89fe8c2258ce74be4f8c", "result_receipt_sha256": "99e3bd0833854807bc963978a20a10499d5ebe374d26041c4df134422b58c2bc", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "56b6a6d966c1cfe5d43417c8f7607f09884b81aa2c4887b66b9fed719c07bd7a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 23160, "pfs": 160.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T08:51:47.828191+00:00", "source_receipt_sha256": "ee7ae3b177970226236ffc37bfb2cff32604ae081d173aa73243559d40244c3a", "signed_final_at": "2026-12-09T08:52:00.216996+00:00", "delivered_ticket_sha256": "a6804fd8b09d51af7b8eeb2b44891ae3541b558ab5794637567c24e93f573962", "settled_ticket_sha256": "d67f262cd74de1045c5905ab72ba01c4cdd90d89004a89fe8c2258ce74be4f8c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 7, "HPI-L": 7}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ロイヤルイブキ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 8, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 13.0, "profit_loss": -5220, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.0, "tickets": 60, "payout": 780} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3ffaec47feb82128`／Learning State `9c4d49da4997`</sub>
