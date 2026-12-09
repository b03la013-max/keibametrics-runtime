# 2026-12-09 SON_07 詳細反省（自動・実購入なし）

- 公式着順：7-1-9-4-3（上位3頭 [7, 1, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_07.r2", "ticket_sha256": "5ce8a8d821b8d0cd30f5da8443eac866e326e861f3dfead984180b58d33f6eef", "frozen_at": "2026-12-09T13:01:23.725197+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2550／損益 -3450／PFS 42.5%
- 参照：{"final_receipt_sha256": "d25c0843b4e6babd42417f595b445c7b5f436cc1360a9251a55cb85761336722", "result_receipt_sha256": "18c4550fe285173c6fafea995003c645d3130e01450db25dc1bc3032ccc51eb3", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3a14879c8bc9de0ec3c20b518d12307950c2e012f54f60b09412303d13982d4f", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2550, "pfs": 19.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T04:03:39.471735+00:00", "source_receipt_sha256": "f5863a2b81a4af7c7e6f3e7441ec959b1477b526e0c89fc3c62914f2777290f6", "signed_final_at": "2026-12-09T04:03:51.179597+00:00", "delivered_ticket_sha256": "584432dc353eecbe9121db5cf3407207bf451790a9928273473c98a4509402cb", "settled_ticket_sha256": "d25c0843b4e6babd42417f595b445c7b5f436cc1360a9251a55cb85761336722"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 1, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 42.5, "profit_loss": -3450, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 42.5, "tickets": 60, "payout": 2550} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e73c28e145ce00ee`／Learning State `a6ec5b0dca69`</sub>
