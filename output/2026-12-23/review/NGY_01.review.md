# 2026-12-23 NGY_01 詳細反省（自動・実購入なし）

- 公式着順：6-4-1-7-3（上位3頭 [6, 4, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 750／損益 -850／PFS 46.9%
- 参照：{"revision": "NGY_01.r2", "ticket_sha256": "2e77211cfa1e905d823c6885044868945af38db4c6b4f505bf085030613752fe", "frozen_at": "2026-12-23T14:01:57.518692+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 550／損益 -2450／PFS 18.3%
- 参照：{"final_receipt_sha256": "e5050be51efa203962975fd4390807ff34ed88c03e5f0dfa7dbf15878f78ecf9", "result_receipt_sha256": "21cdef62dd257ef7947782c6e89c92625e64b068d601fd9092e3759f7e6a949c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "45c030c604b77c026d8f17daa1fb8fbabf8b58297671d9366d1b595094bbc830", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 550, "pfs": 4.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T05:13:08.290607+00:00", "source_receipt_sha256": "dcccdb37e52150fdef37780a7551ed1efefac10515724ac9f244b14856d0734a", "signed_final_at": "2026-12-23T05:13:16.918956+00:00", "delivered_ticket_sha256": "b1287c2cae42a7b683f77e8d929255be4fa1672b73e0e90d69997421f8ac03a7", "settled_ticket_sha256": "e5050be51efa203962975fd4390807ff34ed88c03e5f0dfa7dbf15878f78ecf9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 4, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 18.3, "profit_loss": -2450, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 18.3, "tickets": 30, "payout": 550} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5e041d8eb9757d28`／Learning State `6f04a55a6801`</sub>
