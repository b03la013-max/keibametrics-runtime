# 2026-12-23 URW_05 詳細反省（自動・実購入なし）

- 公式着順：10-1-9-7-3（上位3頭 [10, 1, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 650／損益 -950／PFS 40.6%
- 参照：{"revision": "URW_05.r2", "ticket_sha256": "5467263905ee70f899b33595a2ea2c9d8f795ebda257f1ab6f2ec7a368743ef4", "frozen_at": "2026-12-23T13:42:20.788320+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 650／損益 -2350／PFS 21.7%
- 参照：{"final_receipt_sha256": "f46670b9767e3ed880abccacd764f8c1dadb54d4c7b65ea71af4f587cd816e4d", "result_receipt_sha256": "263a3801022fc2bf98d235b122642976847da17f70921cfc83bab855770bb0da", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ae2f8778e6f4cd64fade3e3c5880c38d97c02da91f81e9b36041d46ada060cd8", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 4470, "pfs": 28.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T04:45:36.160198+00:00", "source_receipt_sha256": "f588b723af1e47220490a8e60bcb7a0ee0c60eee11ddb5a2f12a284505436767", "signed_final_at": "2026-12-23T04:45:45.450298+00:00", "delivered_ticket_sha256": "8b581d263728195ae0926c60ad86556895463ad61c4dc30612fd57f746f69726", "settled_ticket_sha256": "f46670b9767e3ed880abccacd764f8c1dadb54d4c7b65ea71af4f587cd816e4d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.034} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補7頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 1, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 21.7, "profit_loss": -2350, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 21.7, "tickets": 30, "payout": 650} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `be5587d36e730e3a`／Learning State `177868d2b463`</sub>
