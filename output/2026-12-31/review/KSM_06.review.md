# 2026-12-31 KSM_06 詳細反省（自動・実購入なし）

- 公式着順：4-7-1-8-3（上位3頭 [4, 7, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 7／3着 8；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 1600／返還 0／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"revision": "KSM_06.r2", "ticket_sha256": "346cd0d8aafe118e5cab5e9fdec62b6297e7bb3996f7b8d7af9716cbbecd23cd", "frozen_at": "2026-12-31T12:22:18.387489+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1950／損益 -4050／PFS 32.5%
- 参照：{"final_receipt_sha256": "69754648c0f93cb38db0cc0b95a8bc8d6924e3e804bdced55e1bd439da41d4e8", "result_receipt_sha256": "4354d7c212f2308c4cb00af9de341009a62302b1e4fe7814721caee58b2988a4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "eab620b7416f9b29c836a6cee08ee6041c7ee05110a52f36704ae2e7a20094a4", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 29650, "pfs": 282.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T03:25:22.681106+00:00", "source_receipt_sha256": "160d378f08d3ec59585c680d40d064a43ce2320da437afc418a576da01fcbf7e", "signed_final_at": "2026-12-31T03:25:30.721391+00:00", "delivered_ticket_sha256": "dd7ae0f11588b98ae32d31f5f62a012133b3b513ccbe4faa84677351773c51fa", "settled_ticket_sha256": "69754648c0f93cb38db0cc0b95a8bc8d6924e3e804bdced55e1bd439da41d4e8", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 7, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "ORDERED_PAIR_CONFIRM |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 32.5, "profit_loss": -4050, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 32.5, "tickets": 60, "payout": 1950} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `459552edaf6d5220`／Learning State `79b261f26ead`</sub>
