# 2026-12-15 KNZ_11 詳細反省（自動・実購入なし）

- 公式着順：10-3-7-9-5（上位3頭 [10, 3, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 7／3着 10；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_11.r2", "ticket_sha256": "065a3042969bb98ab2189159d79462f145d5b4f3ae2d83a723f48d991fc0ab35", "frozen_at": "2026-12-15T19:22:25.968182+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 2090／損益 -910／PFS 69.7%
- 参照：{"final_receipt_sha256": "ec206ca62fc6f2657cecd189c6e3d0c8459f52619a62e9c66968fd35b169bc6e", "result_receipt_sha256": "3ed8e18adc317a5156e8e8cd20ed96a7db40d93c3d0db8c62b8a5f8cd69e62d6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5b5144b6bf1a5ff05ab6e9465ee52e79a6c5dcae5a8ebcf23a4d204fc19b9d0a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 23820, "pfs": 165.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T10:24:10.633561+00:00", "source_receipt_sha256": "26d112f942056e816b2e9b66efb1b882a357f4a9c4a0540780d59594fe0d6f60", "signed_final_at": "2026-12-15T10:24:24.937873+00:00", "delivered_ticket_sha256": "27bc3586c499184d16df654d00515c0f7f68f6b7c72f736d26f4c8fd6b1cb2bf", "settled_ticket_sha256": "ec206ca62fc6f2657cecd189c6e3d0c8459f52619a62e9c66968fd35b169bc6e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 3, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "ORDERED |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 69.7, "profit_loss": -910, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 69.7, "tickets": 30, "payout": 2090} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0fe96704e9f52ec0`／Learning State `faa987b25694`</sub>
