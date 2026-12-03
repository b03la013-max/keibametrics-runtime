# 2026-12-03 OHI_05 詳細反省（自動・実購入なし）

- 公式着順：1-9-4-3-13（上位3頭 [1, 9, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 660／損益 -40／PFS 94.3%
- 参照：{"revision": "OHI_05.r2", "ticket_sha256": "b571e5eb67d9e4de84e019a3fcf1b3c73dde5ff96f8111a75b3f02580c0bd081", "frozen_at": "2026-12-03T15:55:14.823349+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 3／3着 6；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1020／損益 -4980／PFS 17.0%
- 参照：{"final_receipt_sha256": "3deb0302f2d761167b0c563e3d037b22be45e1ff2dc84e38b3d2229e41175dbb", "result_receipt_sha256": "ad9b4183c107302d15ad4b6081a3713ef86dd860b045693d66a53b87690390db", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a94d5606c7acd2c57bfce23fb7d6c89d309abef10687d85be161f37581dc4a03", "signed_final_ticket_count": 168, "signed_final_total_investment": 16800, "signed_final_settlement": {"invest": 16800, "refund": 0, "effective_invest": 16800, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T07:31:40.687543+00:00", "source_receipt_sha256": "b81430ce99bdb2daf510d9e16ef6b1184b178370e56aae69853bda4e6fedc019", "signed_final_at": "2026-12-03T07:31:54.167697+00:00", "delivered_ticket_sha256": "3f68064fba21185cc89176a45594988ae6a768c45dde65e703da64fa6fd776d1", "settled_ticket_sha256": "3deb0302f2d761167b0c563e3d037b22be45e1ff2dc84e38b3d2229e41175dbb"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 7, "TPI-L": 4, "SRI-L": 9, "T3I-L": 1, "HPI-L": 6}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 3, "third_pre_rank": 6, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 9, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 17.0, "profit_loss": -4980, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": ["PAPER ◎ was the winner", "T3I-L ranked the winner #1 | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 17.0, "tickets": 60, "payout": 1020} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bed34cb74daaf0bb`／Learning State `78873c17c293`</sub>
