# 2026-12-28 OHI_10 詳細反省（自動・実購入なし）

- 公式着順：6-13-9-5-3（上位3頭 [6, 13, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 5／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 1490／損益 790／PFS 212.9%
- 参照：{"revision": "OHI_10.r2", "ticket_sha256": "a2a7375e0e28d2d73d9da31495a9c37aa924f5078cf525a41faa6a69b5e1171b", "frozen_at": "2026-12-28T20:13:36.014817+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 8／2着 1／3着 4；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1320／損益 -4680／PFS 22.0%
- 参照：{"final_receipt_sha256": "3b29b75ba1cb00e6be9f1c48cb31636e6d4f3f95f66899d7b41015ad59053fd6", "result_receipt_sha256": "7957249f1dea7be88af78dad8e5271e94703bd04f1ee7db9909fa60794b00b2c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "cd02510333abb8050a5c2c8835cf0182cb3e2f199a03529d39f4a8eb52ff5d42", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-28T11:17:15.137747+00:00", "source_receipt_sha256": "3be3b58de5513c8e227c5572d750f5b796ebe0003cd8d298eb0227e44ffcb6de", "signed_final_at": "2026-12-28T11:17:33.921628+00:00", "delivered_ticket_sha256": "709318b8037681b719230a3741aaf015d3181d296735fb78df0f93add3e2b13f", "settled_ticket_sha256": "3b29b75ba1cb00e6be9f1c48cb31636e6d4f3f95f66899d7b41015ad59053fd6", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [10]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 8, "SRI-L": 6, "T3I-L": 12, "HPI-L": 7}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 8, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 13, 9], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 22.0, "profit_loss": -4680, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 8, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 22.0, "tickets": 60, "payout": 1320} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4ccac281afa59d38`／Learning State `e45ff419871a`</sub>
