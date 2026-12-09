# 2026-12-09 FNB_01 詳細反省（自動・実購入なし）

- 公式着順：5-12-9-6-1（上位3頭 [5, 12, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2790／損益 2090／PFS 398.6%
- 参照：{"revision": "FNB_01.r2", "ticket_sha256": "f869e8fc2c54b700b6e928c616581963c3fb0ec5790c84c76c57a96cd46ad636", "frozen_at": "2026-12-09T13:55:06.551927+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 7070／損益 1070／PFS 117.8%
- 参照：{"final_receipt_sha256": "34aeb49a859b4f6a83a48388fbb94328c8e05922d88aabb8398d4b804e516a70", "result_receipt_sha256": "e7ce43b4e1a9c0c5b25170067a1c0db0c810a0ae4f2f51958d73cb35d7161fcc", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2c78d0f72b1bd08938954cb337f96208c9c685e397f4f9fdb78b4d2afd63ef99", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 7070, "pfs": 45.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T04:57:12.737988+00:00", "source_receipt_sha256": "a0e1458b48a5cf94b05480637b7714d6198274df4109b29d86d7dcac9ac2a0a1", "signed_final_at": "2026-12-09T04:57:25.960982+00:00", "delivered_ticket_sha256": "d160631278715316da639072ccb42cd6924a97ff00ab4c2671069732982313fa", "settled_ticket_sha256": "34aeb49a859b4f6a83a48388fbb94328c8e05922d88aabb8398d4b804e516a70"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 8, "HPI-L": 1}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補7頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 12, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 117.8, "profit_loss": 1070, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `382cba07d24da23d`／Learning State `6782548bc3ac`</sub>
