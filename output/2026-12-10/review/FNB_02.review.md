# 2026-12-10 FNB_02 詳細反省（自動・実購入なし）

- 公式着順：2-11-8-5-6（上位3頭 [2, 11, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1430／損益 730／PFS 204.3%
- 参照：{"revision": "FNB_02.r2", "ticket_sha256": "f6e434ea4d92467cf8c6d98935ed815225a4c45fa7faf6be82f6b71cb87dff79", "frozen_at": "2026-12-10T14:31:29.772178+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 10490／損益 7490／PFS 349.7%
- 参照：{"final_receipt_sha256": "21d68eb77357d38ed70773fcee9cce5f60967d05322a93aa15b2a2185873f7c9", "result_receipt_sha256": "4580ed438e8f9f7408e1e2abdc5dabe4e1d212a626927b20f3b8a23a050b65d2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "97343a9a6cd6e89e3e7989475036c10a11acbc9c7bc82ac9ace16a04901b5c2a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 10490, "pfs": 72.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T05:32:15.460242+00:00", "source_receipt_sha256": "b72b65a3d810f06ed71a947e890d1c9a155928cf232bcf3331c65825f105b2b9", "signed_final_at": "2026-12-10T05:32:28.219229+00:00", "delivered_ticket_sha256": "70e545f254b6a1f35e9252d9415607e30ca9009e4deef049054826ddbdcd39ff", "settled_ticket_sha256": "21d68eb77357d38ed70773fcee9cce5f60967d05322a93aa15b2a2185873f7c9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（フェアリーランド）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 11, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 349.7, "profit_loss": 7490, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fd16aa293c0b95ec`／Learning State `0422b1567d5a`</sub>
