# 2026-12-02 OHI_10 詳細反省（自動・実購入なし）

- 公式着順：2-12-6-10-4（上位3頭 [2, 12, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 9／2着 3／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_10.r2", "ticket_sha256": "36053f2a4c4d54af68ad76f5955ee8ccea3c1eeb26eb4b5d285f535953c9b6c9", "frozen_at": "2026-12-02T18:45:13.071383+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 3／3着 4；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 4220／損益 -1780／PFS 70.3%
- 参照：{"final_receipt_sha256": "f1bb863131f29b557dcd0f45ad2034d60910a7588a360a3088e4777758fca1f8", "result_receipt_sha256": "03b145ea475a105a2fbddeef2eb49f64369dccbc20d7ab4688137a13527d7c87", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1333662b7b98d2bc991e72e0e60bc54d98c604b9bdab6d1d270aabce7d81388b", "signed_final_ticket_count": 192, "signed_final_total_investment": 19200, "signed_final_settlement": {"invest": 19200, "refund": 0, "effective_invest": 19200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-02T10:21:09.825117+00:00", "source_receipt_sha256": "3cdf9255922334bf6f1f6ccc448596c60bc65b2fe6f08f786e39280dc01b9738", "signed_final_at": "2026-12-02T10:21:25.529521+00:00", "delivered_ticket_sha256": "cad771eb30129d7ea5f8fdf5c4928283d5b118ece764abb9786731551c004552", "settled_ticket_sha256": "f1bb863131f29b557dcd0f45ad2034d60910a7588a360a3088e4777758fca1f8"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 5, "T3I-L": 8, "HPI-L": 5}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 12, 6], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 70.3, "profit_loss": -1780, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 70.3, "tickets": 60, "payout": 4220} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9db35e0eef89b8e3`／Learning State `971287664c5f`</sub>
