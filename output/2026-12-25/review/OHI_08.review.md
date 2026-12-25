# 2026-12-25 OHI_08 詳細反省（自動・実購入なし）

- 公式着順：5-7-8-9-1（上位3頭 [5, 7, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 9；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 500／返還 200／払戻 170／損益 -330／PFS 34.0%
- 参照：{"revision": "OHI_08.r2", "ticket_sha256": "feca4f1f94f8f0eee36f189a8134fdac23c6c7e12cbd9340e26a772391b8efc3", "frozen_at": "2026-12-25T18:19:14.934838+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1020／損益 -1980／PFS 34.0%
- 参照：{"final_receipt_sha256": "5207968428185fa11427eb4a428467e4490ee73d50f265f067c637648a9a3ca5", "result_receipt_sha256": "fee639a67c8421498b60b1b171b45fb7112b83c34d8f949c8e5cf7c29fdc9fee", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3798a8ca9d368a6055f50f68ce7cbdcd37404b89ef905581bbcde2859996cc22", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 1500, "effective_invest": 14100, "payout": 6900, "pfs": 48.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T09:20:23.006489+00:00", "source_receipt_sha256": "b4e9c0a62992abed1b515a67c89e3a76e1e3bc4ed743ed43ab82d0573ed78cc4", "signed_final_at": "2026-12-25T09:20:36.899344+00:00", "delivered_ticket_sha256": "5cb4a5f7ca46578c53b04bab1fb9f62f4e39489d5922f3bbc1d2e5887fa24e99", "settled_ticket_sha256": "5207968428185fa11427eb4a428467e4490ee73d50f265f067c637648a9a3ca5", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [3]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 34.0, "profit_loss": -1980, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 34.0, "tickets": 30, "payout": 1020} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `852a9d3f96a17e12`／Learning State `3c7fd721bb81`</sub>
