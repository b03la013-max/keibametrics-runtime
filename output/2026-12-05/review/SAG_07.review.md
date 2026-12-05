# 2026-12-05 SAG_07 詳細反省（自動・実購入なし）

- 公式着順：6-5-3-4-1（上位3頭 [6, 5, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 3／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_07.r2", "ticket_sha256": "092015ab475e2282f8fad4e9971e8a5ae0e440ee3d06c62904df0fef3c753301", "frozen_at": "2026-12-05T17:20:10.305331+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 21430／損益 15430／PFS 357.2%
- 参照：{"final_receipt_sha256": "ef0193feb1e55606e75d40ae5f73c8da11f2b09899cff4fd954c3220d31ad99a", "result_receipt_sha256": "835649eb25ac22b984a7aee3f32ed8bc48f52ecdda167649e63e413d55986f35", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f29ecba8dab39c89e4065c90fbc67c88dc0cbbdffe216a93d0e65560ceacac89", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 148530, "pfs": 952.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-05T08:23:42.557814+00:00", "source_receipt_sha256": "871120ed866f7d322d955c67c33b0017b5f2ad1144205fba58bb4de5cd1f70be", "signed_final_at": "2026-12-05T08:23:55.709999+00:00", "delivered_ticket_sha256": "0a73c2619cf10df36329fd4875b3844c78c74cce8d8ddd4dfc999bd177e48f6e", "settled_ticket_sha256": "ef0193feb1e55606e75d40ae5f73c8da11f2b09899cff4fd954c3220d31ad99a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 4}, "ruled_neutral_share": 0.075} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | OK | {"pfs": 357.2, "profit_loss": 15430, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `61f2ca2384b6f9cc`／Learning State `fccc7843131e`</sub>
