# 2026-12-29 OHI_04 詳細反省（自動・実購入なし）

- 公式着順：4-3-10-6-8（上位3頭 [4, 3, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 7／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_04.r2", "ticket_sha256": "6d52c8f5de791006a2edd17d411d7c6eef7904ac8665dc89d48c6a095a709a7c", "frozen_at": "2026-12-29T11:53:25.259468+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 9／2着 3／3着 10；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 440／損益 -5560／PFS 7.3%
- 参照：{"final_receipt_sha256": "a355c1a9b3c4f686d9c247ab2a369a86e960b7ae88350e0b0fb1a545aa858e9e", "result_receipt_sha256": "8a90cca17cf716d6e903c67d1920261811797f402008f0369b6e8c6d398a9240", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "30e5c7cf9fc21494649599889f0741a7f2a2ef046417743756ba624b75ec1dc6", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T02:56:42.500215+00:00", "source_receipt_sha256": "8d96fe7e093ab8f3071e314b1e2a8fe38158484365ad39430c346c03fd71b90f", "signed_final_at": "2026-12-29T02:56:52.172781+00:00", "delivered_ticket_sha256": "3f2b81e0d087fe4132b41c14674ff445bf3af2b1142f4d6ae1b25654ab2874ce", "settled_ticket_sha256": "a355c1a9b3c4f686d9c247ab2a369a86e960b7ae88350e0b0fb1a545aa858e9e", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 7, "SRI-L": 7, "T3I-L": 9, "HPI-L": 9}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 9, "second_pre_rank": 3, "third_pre_rank": 10, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 3, 10], "rescues": [], "supports": ["P2_ROLE_CONFIRMED"], "misses": ["WINNER_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 7.3, "profit_loss": -5560, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 9, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 7.3, "tickets": 60, "payout": 440} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `56107da6e4682f58`／Learning State `b6aee77d5a0b`</sub>
