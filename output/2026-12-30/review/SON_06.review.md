# 2026-12-30 SON_06 詳細反省（自動・実購入なし）

- 公式着順：7-4-2-9-8（上位3頭 [7, 4, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 400／損益 -300／PFS 57.1%
- 参照：{"revision": "SON_06.r2", "ticket_sha256": "c6bdefc55e280254ef870b0ba61620fa5e3c5b8555871d4c2d931796f3fc91bf", "frozen_at": "2026-12-30T12:32:18.028948+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 1／3着 2；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1710／損益 -4290／PFS 28.5%
- 参照：{"final_receipt_sha256": "ec160ca2b429a73d405ebe0243d47d55f8b325462aa900e2224c2047530f1162", "result_receipt_sha256": "532d4e8adec02ae9a303e01645148bf187816abb1a93ebdaaab8f4a3e54b1acb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a31d1ea1513a09b7f4044d418b4b6b0ff23c02628d2dad1c72fa443eec482fb2", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T03:34:07.016671+00:00", "source_receipt_sha256": "87cfb0f6939185ddbd62ad59d35c2c96f84f0bf917b1d17ff5c1afb73ff99b97", "signed_final_at": "2026-12-30T03:34:14.676849+00:00", "delivered_ticket_sha256": "52be25928950cc52586ad1ea818b361988dc3d79f27c2e04cc72ca297b72190d", "settled_ticket_sha256": "ec160ca2b429a73d405ebe0243d47d55f8b325462aa900e2224c2047530f1162", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 6, "SRI-L": 5, "T3I-L": 6, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（メイショウサトユキ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 4, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 28.5, "profit_loss": -4290, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 28.5, "tickets": 60, "payout": 1710} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `efa598113512fbfc`／Learning State `b18a057e6189`</sub>
