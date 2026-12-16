# 2026-12-16 KSM_09 詳細反省（自動・実購入なし）

- 公式着順：4-7-2-5-6（上位3頭 [4, 7, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 5／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_09.r2", "ticket_sha256": "7de683621dd7bb91ac022c7cf3b3714d3ae420ed45cc7868359bee28efe70a91", "frozen_at": "2026-12-16T14:28:49.658858+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 550／損益 -2450／PFS 18.3%
- 参照：{"final_receipt_sha256": "b0100da438af2e16540e3f6c5fb1b151b93c80b941ed398048cf0ecead03870a", "result_receipt_sha256": "c795558544c21799f096b973ccd668ecf02fc6352aaaedc75518c1506a1b355e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5af1267e6f638c1ebfed46e6511f96912df238ea12477422af18fd78d0ce4c95", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 1910, "pfs": 18.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T05:39:09.956982+00:00", "source_receipt_sha256": "4bdfdeb214726ffb107f18d9d718f3ba30c34cbc4050a0ed9a6800d443cc109e", "signed_final_at": "2026-12-16T05:39:18.241025+00:00", "delivered_ticket_sha256": "65e5d0d815df1592b35832910dc6a06212606a236b72775dd6dd7fc33bff364c", "settled_ticket_sha256": "b0100da438af2e16540e3f6c5fb1b151b93c80b941ed398048cf0ecead03870a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 4, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 7, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 18.3, "profit_loss": -2450, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 18.3, "tickets": 30, "payout": 550} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `52db0759afe1b103`／Learning State `efd75b8f813d`</sub>
