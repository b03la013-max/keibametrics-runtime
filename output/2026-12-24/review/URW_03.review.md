# 2026-12-24 URW_03 詳細反省（自動・実購入なし）

- 公式着順：7-9-10-2-3（上位3頭 [7, 9, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 11；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 180／損益 -520／PFS 25.7%
- 参照：{"revision": "URW_03.r2", "ticket_sha256": "5aa6a6ffe2574eef35950e61482efee1a9d50c68fd933a1383c7445ce091f440", "frozen_at": "2026-12-24T12:32:22.846678+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 11；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 590／損益 -2410／PFS 19.7%
- 参照：{"final_receipt_sha256": "709ec7321cb828ec13570d1fda5c470a90b6be2b8963632abd75106903ee6b4b", "result_receipt_sha256": "377156e996206fd0ef4cf3a426868213a2ce333b9db7bf50f04da0d07987118a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d44a2e13914b5f36f5db9250a58eee918c487d4ccec6ca6dd9d618a44d522464", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 7000, "pfs": 48.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T03:35:32.599791+00:00", "source_receipt_sha256": "900110bdfbe58eb9f83d655c3893bf19f6f08952abaf0a3078303ca58ca2bd99", "signed_final_at": "2026-12-24T03:35:46.587527+00:00", "delivered_ticket_sha256": "ce84663fe6d0affb9d91012dd526f47b62b11c1e472d3161aef2831b3354b9f3", "settled_ticket_sha256": "709ec7321cb828ec13570d1fda5c470a90b6be2b8963632abd75106903ee6b4b", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 10, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 11, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 9, 10], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAI |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 19.7, "profit_loss": -2410, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 19.7, "tickets": 30, "payout": 590} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ad37f5f1371e1201`／Learning State `99cadbee4a80`</sub>
