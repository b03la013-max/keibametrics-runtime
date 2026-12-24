# 2026-12-24 OHI_10 詳細反省（自動・実購入なし）

- 公式着順：3-8-1-5-2（上位3頭 [3, 8, 1]）
- 距離帯：LONG(>2100)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 4／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_10.r2", "ticket_sha256": "43dff16a794d4b1bc2e2628ca8df793d40ba5c94e71319245eb87597b45d354f", "frozen_at": "2026-12-24T19:26:23.373571+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 1／3着 2；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 910／損益 -2090／PFS 30.3%
- 参照：{"final_receipt_sha256": "638f4a1c6ed959f1dd15f945dfd83b25772b2f8cfa8e9d7659f776dd5290e111", "result_receipt_sha256": "35428658047b79efb21324bb450b9e0eab8b08c3f8cc39aca1e660c8f149d0ac", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "654491495082e099a47d7c2df23dc498f2229307f8f813ceb1556da767a0519b", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T10:37:08.559722+00:00", "source_receipt_sha256": "e4b7f807a639c08d0699b7492c62ca150c94cb8b6ffe2fbb71a430d063eb6679", "signed_final_at": "2026-12-24T10:37:21.425382+00:00", "delivered_ticket_sha256": "42c4fe17ea842eddcf7df883b7e69aa2fc196d9af68f0ca091d4798f96284b2a", "settled_ticket_sha256": "638f4a1c6ed959f1dd15f945dfd83b25772b2f8cfa8e9d7659f776dd5290e111", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 6, "T3I-L": 4, "HPI-L": 7}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 8, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED"], "mi |
| TICKET | OK | {"head_local_p2": null, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fal |
| CAPITAL | ISSUE | {"pfs": 30.3, "profit_loss": -2090, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 30.3, "tickets": 30, "payout": 910} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `07a326c8ef71092c`／Learning State `b48d70f3e20f`</sub>
