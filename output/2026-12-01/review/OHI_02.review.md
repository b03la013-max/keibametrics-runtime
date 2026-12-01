# 2026-12-01 OHI_02 詳細反省（自動・実購入なし）

- 公式着順：9-5-2-10-11（上位3頭 [9, 5, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_02.r2", "ticket_sha256": "73b8d57306c88ee0be5164ed778d589ce727644d3929846fa4effedce96452dd", "frozen_at": "2026-12-01T14:17:01.830666+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 10／2着 1／3着 5；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 3930／損益 -2070／PFS 65.5%
- 参照：{"final_receipt_sha256": "7614b5b60a390f530f7b4d1c4b9702c34a194c75b6f75093381883c9bb723ca0", "result_receipt_sha256": "418d3f1d0811cf6c9679ac5e60518b44330ad2ce03a6afb8ca8c3ead660060e6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7a6cf4fd008a6da208ef2d195141c68e5acca31afaa69036caf179101f47e94d", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 2110, "pfs": 11.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T05:53:59.828868+00:00", "source_receipt_sha256": "b90b0c6ad796d49b5ed95c24163ecd4f41cf71b3af2d76486532daabf6a09fe1", "signed_final_at": "2026-12-01T05:54:13.610480+00:00", "delivered_ticket_sha256": "e56be2e9f72495703f010c8e7fc26cb4738eee1eed482dcfa07070563e536df7", "settled_ticket_sha256": "7614b5b60a390f530f7b4d1c4b9702c34a194c75b6f75093381883c9bb723ca0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 10, "TPI-L": 10, "SRI-L": 10, "T3I-L": 13, "HPI-L": 8}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 10, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 5, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 65.5, "profit_loss": -2070, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 10, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 65.5, "tickets": 60, "payout": 3930} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e11ca10281d352d3`／Learning State `0a3260848a09`</sub>
