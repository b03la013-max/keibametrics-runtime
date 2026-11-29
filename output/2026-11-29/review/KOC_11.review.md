# 2026-11-29 KOC_11 詳細反省（自動・実購入なし）

- 公式着順：10-9-1-7-8（上位3頭 [10, 9, 1]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 1／3着 7；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_11.r2", "ticket_sha256": "ba03141a39569df9ca491754b29f01ad41dc54d9c2e59e9db585af33f82fd0e0", "frozen_at": "2026-11-29T19:35:05.420128+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 11210／損益 5210／PFS 186.8%
- 参照：{"final_receipt_sha256": "d07ed553be19aaf443cbd40665da7870d0609f958e76bc644b882a77c55e72ce", "result_receipt_sha256": "2e04a091248765c5149d22f62d56f9d276944bd24caadcef27fbbd6d55d76835", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "20497cd56a2b4e30cbff2d3a8f5f57d56472e1cb241db914824261fe5eba2083", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 11210, "pfs": 71.9}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T11:10:34.364634+00:00", "source_receipt_sha256": "1d4e3ed607017f062b2f23b24710bfe09f82ab9adf23ae48c28b05f6188796f8", "signed_final_at": "2026-11-29T11:10:47.623083+00:00", "delivered_ticket_sha256": "48fd193e9e4dc2a161e87db957187873516d1e408d58c196413cafacf3465c55", "settled_ticket_sha256": "d07ed553be19aaf443cbd40665da7870d0609f958e76bc644b882a77c55e72ce"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 6, "HPI-L": 7}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 9, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 186.8, "profit_loss": 5210, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b392941ee7d7675c`／Learning State `aff952985a5b`</sub>
