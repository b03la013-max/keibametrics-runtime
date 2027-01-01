# 2027-01-01 NGY_05 詳細反省（自動・実購入なし）

- 公式着順：3-11-10-12-8（上位3頭 [3, 11, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 6／2着 5／3着 4；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_05.r2", "ticket_sha256": "864de3e5b93ab04b799af6b12d4a71174b68be93bdb6436369bc3833cd302518", "frozen_at": "2027-01-01T13:57:18.237386+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 8／2着 9／3着 4；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 18880／損益 12880／PFS 314.7%
- 参照：{"final_receipt_sha256": "6919c961bda95a4b1b1489372355b8de9534b1834dff2b61a46646d518ddac97", "result_receipt_sha256": "2435344b17d6e59070cd9acf7a05211b7efcadc6fa82643cd36ecbfdf92858eb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "59c4d1aee02cd2e8f417bd3678996603ce0716eb7e1aad0d67758e6ab1a085c7", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T04:58:51.464653+00:00", "source_receipt_sha256": "00e75a74c6a60d02b75a11142bdca584724f8dcd87eb600892068eb249c1ab40", "signed_final_at": "2027-01-01T04:59:00.765446+00:00", "delivered_ticket_sha256": "d629751f6d4a10e51bfe08e3a489fba08bce96b240fca9337173e044960b00ea", "settled_ticket_sha256": "6919c961bda95a4b1b1489372355b8de9534b1834dff2b61a46646d518ddac97", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 9, "TPI-L": 8, "SRI-L": 9, "T3I-L": 5, "HPI-L": 7}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 8, "second_pre_rank": 9, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 11, 10], "rescues": ["P2_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFIRM |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 314.7, "profit_loss": 12880, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 8, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e50c18f62cbb114c`／Learning State `6228635cce59`</sub>
