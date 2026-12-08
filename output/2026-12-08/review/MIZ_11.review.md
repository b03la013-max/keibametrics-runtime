# 2026-12-08 MIZ_11 詳細反省（自動・実購入なし）

- 公式着順：5-2-8-4-7（上位3頭 [5, 2, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 9／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 300／損益 -400／PFS 42.9%
- 参照：{"revision": "MIZ_11.r2", "ticket_sha256": "c0714cd73dfbc5c1fa487289efc1dca6c879b2b2f22e786574068286c4c0a0a3", "frozen_at": "2026-12-08T15:45:31.619922+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 45510／損益 39510／PFS 758.5%
- 参照：{"final_receipt_sha256": "82fafba2661d90f81f7aea86f610eb5c1ba068c6cc15b023d7ea896070c7c763", "result_receipt_sha256": "cd98ad02b9c16f860e8a9c419bc3667d8c1a094ce801fabf625c37ffc97c1770", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3a6cbe4bba4cccf051494dbeecc25478266f1ae3010ff8c8495fb03af60b63b8", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 45510, "pfs": 316.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T06:50:27.087000+00:00", "source_receipt_sha256": "1cc4357bffadcafc1fce626f5b2616e18d0b7610d7a99f954dfa2631d892695e", "signed_final_at": "2026-12-08T06:50:38.390801+00:00", "delivered_ticket_sha256": "22d6ad992114f4a884d392beda9e24e42c28f99c2a342df2a8d186752595946a", "settled_ticket_sha256": "82fafba2661d90f81f7aea86f610eb5c1ba068c6cc15b023d7ea896070c7c763"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 2, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 758.5, "profit_loss": 39510, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b0babae87c4b7323`／Learning State `b411dabee587`</sub>
