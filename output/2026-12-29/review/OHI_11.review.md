# 2026-12-29 OHI_11 詳細反省（自動・実購入なし）

- 公式着順：6-3-14-10-13（上位3頭 [6, 3, 14]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 7／2着 5／3着 2；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "OHI_11.r2", "ticket_sha256": "ed43cf67d7b7c561014d38e10e00920a26725ada284c7e049226fd0ca267a9cb", "frozen_at": "2026-12-29T16:27:08.578388+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 8／2着 6／3着 2；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "ce4cc1f2da68db73b5d59322832bdf282eabb88ca237a2ae34c2889413cc72d0", "result_receipt_sha256": "266c145e8eabcffb2a15c1386146e0369b9267c02e310cede65cefe374ca7dcd", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2edb0deab4b72737b74c17b2b6c4115e6641687a1ddb10d06d8f04dbc3de18ef", "signed_final_ticket_count": 204, "signed_final_total_investment": 20400, "signed_final_settlement": {"invest": 20400, "refund": 0, "effective_invest": 20400, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T07:34:13.647884+00:00", "source_receipt_sha256": "af2520750ceed61719f3baebc924d17401c5609b4ce25843fc8f61597da8c1c2", "signed_final_at": "2026-12-29T07:34:27.496704+00:00", "delivered_ticket_sha256": "fd6b9f8d4504ed845f1aba9dce9bbedd93b3c97aa2756aeb4a373fde5eb7e9c8", "settled_ticket_sha256": "ce4cc1f2da68db73b5d59322832bdf282eabb88ca237a2ae34c2889413cc72d0", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 9, "TPI-L": 7, "SRI-L": 8, "T3I-L": 9, "HPI-L": 6}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 8, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 3, 14], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 8, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e536a64fe67d684d`／Learning State `1fedd5d289cc`</sub>
