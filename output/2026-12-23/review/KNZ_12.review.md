# 2026-12-23 KNZ_12 詳細反省（自動・実購入なし）

- 公式着順：1-3-8-4-11（上位3頭 [1, 3, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 9／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_12.r2", "ticket_sha256": "233b4f5dcba9b024427d9a2312299feca79db1b420813ef1252c3eeb4d1535d7", "frozen_at": "2026-12-23T18:02:08.762242+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 10／2着 2／3着 6；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "018172f88694dee36132cdcdec44cd24fcfa168071cb24b3e5cfcf34fbd056de", "result_receipt_sha256": "36bc14bf2af2e2211282406703e891af48608cf2bcbe56e074472116ce9ec7ce", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2f89839ccacbd0d96da52051338ed5fd504a79ec843a474184184a50e7d7a39d", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 35670, "pfs": 228.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T09:04:40.397945+00:00", "source_receipt_sha256": "b05e6a4eed87d8e797f416dfda2a41a65b6ef2b68fe9052eb01374f794f4af1b", "signed_final_at": "2026-12-23T09:04:49.469243+00:00", "delivered_ticket_sha256": "c2cd873fdfd6e87850f33ad224c846dc89d0f42b3488c8792877a7c6e9e051e5", "settled_ticket_sha256": "018172f88694dee36132cdcdec44cd24fcfa168071cb24b3e5cfcf34fbd056de"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 11, "TPI-L": 11, "SRI-L": 11, "T3I-L": 10, "HPI-L": 11}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 10, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 3, 8], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 10, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `52806d76bddb6e50`／Learning State `253cb283141a`</sub>
