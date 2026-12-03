# 2026-12-03 KSM_01 詳細反省（自動・実購入なし）

- 公式着順：5-1-4-7-8（上位3頭 [5, 1, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 3／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_01.r2", "ticket_sha256": "f9b149760860b01068655ac8b8172588d6d24c1825aa55fc073ebf5474f555a8", "frozen_at": "2026-12-03T09:46:19.785614+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 7130／損益 1130／PFS 118.8%
- 参照：{"final_receipt_sha256": "fd8cc4b3c2a41c780b6c94d6b28cfceadf7ff7b5fb49c580d6ee876d1481e75a", "result_receipt_sha256": "7d80383da1ab89362b1e4f42c7af11eb72b3c0b406a55bf92650124396ad74ad", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "91a1ee47e270836c05bf3e9dd8e6662d1464407778bb13467aa79d072d14f15c", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 7130, "pfs": 79.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-03T00:47:46.990916+00:00", "source_receipt_sha256": "739ad31b79b934184ebc5c06ec626776361449a89f87ca62aaa9820f2f5f7dc5", "signed_final_at": "2026-12-03T00:47:56.469192+00:00", "delivered_ticket_sha256": "ef78d64fd46298449be895267053676ebafa0757c3b2068cf9b474b2ff4d27c4", "settled_ticket_sha256": "fd8cc4b3c2a41c780b6c94d6b28cfceadf7ff7b5fb49c580d6ee876d1481e75a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 4}, "ruled_neutral_share": 0.138} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ブラックレイシ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 1, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 118.8, "profit_loss": 1130, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fed86035ddbaa9a0`／Learning State `cca9585961d8`</sub>
