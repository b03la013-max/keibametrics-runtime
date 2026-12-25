# 2026-12-25 OHI_10 詳細反省（自動・実購入なし）

- 公式着順：12-10-11-4-5（上位3頭 [12, 10, 11]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 7／2着 10／3着 8；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_10.r2", "ticket_sha256": "5d346ae28ac1ba36976531b94338e00cfad0717ac2df3285fcfdca87d689c99e", "frozen_at": "2026-12-25T19:26:27.042183+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 8／2着 4／3着 9；W False・P2 True・P3 True
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "b4fdad59a5fd79eb1b836b798cb760bbe8070a379bf46fd6fc279ab71556d46c", "result_receipt_sha256": "0fe21dbfd85285d7e346a5d0379cb11a2c605b83605d5da4f581058b20233d88", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "518193b2076eb8eb145e696958ade4b74ee7c92f260394ba067e3bf76159fc19", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T10:37:25.335822+00:00", "source_receipt_sha256": "fe13a536dcbddc108b58e361c6457530885d66df412b8793b97238cc486dba00", "signed_final_at": "2026-12-25T10:37:40.815276+00:00", "delivered_ticket_sha256": "3bd01fb9394021760c775ed38229c44e0fb5a0ca29c5d5743f45b1ed51aa24eb", "settled_ticket_sha256": "b4fdad59a5fd79eb1b836b798cb760bbe8070a379bf46fd6fc279ab71556d46c", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [8]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 6, "T3I-L": 11, "HPI-L": 2}, "ruled_neutral_share": 0.002} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 8, "second_pre_rank": 4, "third_pre_rank": 9, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 10, 11], "rescues": ["WINNER_ROLE_RESCUE", "ORDERED_PAIR_RESCUE"], " |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 8, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f9e3737288ed9a59`／Learning State `ed8a2e1c8c9c`</sub>
