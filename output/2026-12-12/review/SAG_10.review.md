# 2026-12-12 SAG_10 詳細反省（自動・実購入なし）

- 公式着順：2-9-5-8-1（上位3頭 [2, 9, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 4／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1010／損益 310／PFS 144.3%
- 参照：{"revision": "SAG_10.r2", "ticket_sha256": "03a5e3fb6a637ad98661fd594a2dc66968dfe4fdeb4f6ea85840529e6f499be7", "frozen_at": "2026-12-12T18:51:12.473833+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 5290／損益 2290／PFS 176.3%
- 参照：{"final_receipt_sha256": "a933db9b025e337974ffa2b39ab27d67d73ec5bdd3fa735afb29a6d10d0de077", "result_receipt_sha256": "73c3b982ba044933ab9d314971683a396ae3d4bb98c4d70f6db31115b369e720", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "feb13c3cddeb8e05e9e28191a43767a5609082e21651b21b5703fc69e27ba48e", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 5290, "pfs": 44.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-12T09:53:44.664033+00:00", "source_receipt_sha256": "b35c660a8d1d9ef8377b6e85844df88ffe5806aa1507062949013fc88004365e", "signed_final_at": "2026-12-12T09:53:57.638290+00:00", "delivered_ticket_sha256": "1b54a4d25f5b48e15ffac413612012c7c15f359972670f17df4fb0733c51dcf7", "settled_ticket_sha256": "a933db9b025e337974ffa2b39ab27d67d73ec5bdd3fa735afb29a6d10d0de077"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ミッキージェントル）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 9, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 176.3, "profit_loss": 2290, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3455b9a83c57ddbb`／Learning State `0f3eb76eec7c`</sub>
