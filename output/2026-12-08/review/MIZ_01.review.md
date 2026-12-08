# 2026-12-08 MIZ_01 詳細反省（自動・実購入なし）

- 公式着順：2-5-7-8-4（上位3頭 [2, 5, 7]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 4／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 410／損益 -290／PFS 58.6%
- 参照：{"revision": "MIZ_01.r2", "ticket_sha256": "614dc8da29c5c5b88d26a7eaafcd56ccb9a3d9fe9286d5ba07a6404f0576ea41", "frozen_at": "2026-12-08T09:45:14.411066+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 710／損益 -5290／PFS 11.8%
- 参照：{"final_receipt_sha256": "33a16c3e95775864181ce612fce076a40d6ecb31af084649ab616f80189187b6", "result_receipt_sha256": "a3266f47caf1eed0722089bcf7ec92e5a0564ddd73dd59d0b5c68f4e26694b81", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "edce5e8b1edd781173743d6f48313a6fd273a9fd12c56ebac8713397e4bf0058", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 710, "pfs": 5.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T00:48:30.347951+00:00", "source_receipt_sha256": "56082cb507cc2d56b02c4792365f4fa8bb2287309211c195c27254e8de7c7dbc", "signed_final_at": "2026-12-08T00:48:41.793822+00:00", "delivered_ticket_sha256": "57a6dfa0dddb2b8e4d59647ff8b7751ee65ab3fc20d4784c069ea729be6d77f1", "settled_ticket_sha256": "33a16c3e95775864181ce612fce076a40d6ecb31af084649ab616f80189187b6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [1]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 4, "SRI-L": 2, "T3I-L": 2, "HPI-L": 4}, "ruled_neutral_share": 0.138} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 7], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 11.8, "profit_loss": -5290, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 11.8, "tickets": 60, "payout": 710} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9fd2627139ab1946`／Learning State `02a9935d21c5`</sub>
