# 2027-01-02 KAW_10 詳細反省（自動・実購入なし）

- 公式着順：5-2-1-6-7（上位3頭 [5, 2, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 2／2着 5／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1480／損益 780／PFS 211.4%
- 参照：{"revision": "KAW_10.r2", "ticket_sha256": "cf9c1d09a7c2d19ec88c0267162f7ba4eb0df764ec601095288da7ca3168604e", "frozen_at": "2027-01-02T15:17:26.397277+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 12／3着 1；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "1169723b7edc73bcc6dc02e1d1c26776ba8c75d89f227c04de02e4dfe7b5ecdb", "result_receipt_sha256": "70aceeb136034c186d81d7f549c75966126e5c450484c14ddd3ae46cdb24a8f0", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "aa6f0eda2c78f7cd0c6b8ddf9e0e38fa3bf810c131f9c825524f65090810a6f7", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 1170, "pfs": 6.5}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T06:19:14.635352+00:00", "source_receipt_sha256": "f7efb8b2e251fe2f409385589239625fd72df17c5e6363aaefcf8c77f4a443fb", "signed_final_at": "2027-01-02T06:19:30.480104+00:00", "delivered_ticket_sha256": "be3f2d0880d3e797afcfcb1b017827be209b07a0b376e9763d6492bdcd76cc75", "settled_ticket_sha256": "1169723b7edc73bcc6dc02e1d1c26776ba8c75d89f227c04de02e4dfe7b5ecdb", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 7, "TPI-L": 7, "SRI-L": 7, "T3I-L": 10, "HPI-L": 6}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 12, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 2, 1], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `462fb4ce01140e23`／Learning State `4e92bd7cb579`</sub>
