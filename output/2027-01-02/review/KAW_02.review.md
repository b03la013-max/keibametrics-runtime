# 2027-01-02 KAW_02 詳細反省（自動・実購入なし）

- 公式着順：10-5-2-6-1（上位3頭 [10, 5, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1120／損益 420／PFS 160.0%
- 参照：{"revision": "KAW_02.r2", "ticket_sha256": "cc974902cf9a7e4d0d1f8610eaa8be309fdb9ff373377a9e2965be1016eb6a9d", "frozen_at": "2027-01-02T10:52:22.677721+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6200／損益 200／PFS 103.3%
- 参照：{"final_receipt_sha256": "e957632900c085405f1dca04fb89d7d7ebe7d5332822db132fb3c7828308a43b", "result_receipt_sha256": "1d08467323e1a20cc297f70027e03514fda2990821707caea88244d54ea161b4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "413e96810cd42d1eaeb6cba5ff8d65b0ee948baefd73728c813071b00798ee40", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 6200, "pfs": 47.0}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T01:53:31.930018+00:00", "source_receipt_sha256": "3dfda6abf8efd67d8384f28955b2a02ea141d39c8fc0e33275c7312a7a59bdba", "signed_final_at": "2027-01-02T01:53:47.831219+00:00", "delivered_ticket_sha256": "68073c9f781cdb23be1254152988940c5fc5f844c2357847dc2f73b5173c2ec3", "settled_ticket_sha256": "e957632900c085405f1dca04fb89d7d7ebe7d5332822db132fb3c7828308a43b", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補6頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 5, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 103.3, "profit_loss": 200, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c23a8aec618087f1`／Learning State `f3b233f459e1`</sub>
