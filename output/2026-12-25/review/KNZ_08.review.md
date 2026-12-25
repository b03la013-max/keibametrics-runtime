# 2026-12-25 KNZ_08 詳細反省（自動・実購入なし）

- 公式着順：2-6-1-5-3（上位3頭 [2, 6, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 5／3着 7；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_08.r2", "ticket_sha256": "3f8f7e4f5d79c62dfaace07d03f477cdad5993201a3b6565b0740a688609231f", "frozen_at": "2026-12-25T15:32:22.805166+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 9580／損益 6580／PFS 319.3%
- 参照：{"final_receipt_sha256": "703cec41e22244d264fa196e1814a2298be27cd1761e86eac906bfed0e4396c9", "result_receipt_sha256": "5a7911a0e087f3b3b6d8f0456cc0948cf464d15452295b17de4af60da7996d33", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a67bc5d245e956f7dd7fa53ba4321e1c3766a96a92c6eec8a27d0015a64ee749", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 49550, "pfs": 375.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T06:34:31.879451+00:00", "source_receipt_sha256": "acdfa1a4da996e1cfcb4c1949aa6c4ffcd0c05382b3e933f2376fc6cae569a6e", "signed_final_at": "2026-12-25T06:34:44.607122+00:00", "delivered_ticket_sha256": "0335acf791c597c0548120d975ff04cb67778c0c606900d03f992f4c7fc7af0d", "settled_ticket_sha256": "703cec41e22244d264fa196e1814a2298be27cd1761e86eac906bfed0e4396c9", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 6, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": false, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | OK | {"pfs": 319.3, "profit_loss": 6580, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | {"status": "PASS", "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": true, "ordered_exact_ticket_coverag | >=30 races: MEC ordered-pair coverage already complete when roles hit | audit MEC coverage on frozen FINALs where W/P2 hit | ordered-pair conversion rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `08159889b15fe852`／Learning State `09311d7abbd3`</sub>
