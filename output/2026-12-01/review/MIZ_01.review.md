# 2026-12-01 MIZ_01 詳細反省（自動・実購入なし）

- 公式着順：8-12-4-2-10（上位3頭 [8, 12, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 13730／損益 13030／PFS 1961.4%
- 参照：{"revision": "MIZ_01.r2", "ticket_sha256": "d34a5868ca20a57f363a1f92162c43667cf485bf11d0589c364bcb82d725d663", "frozen_at": "2026-12-01T11:01:27.522953+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2950／損益 -3050／PFS 49.2%
- 参照：{"final_receipt_sha256": "1243668892b4e365699cb54066e1b21e86aac8a245b51a5933f337b4e9785a47", "result_receipt_sha256": "e7b895b864f3a98537dd2eafe89e89a84bb79a8386bb911a3d79a9d20b39d753", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "eae348446e832195a56ed511161a7d7e20cc67103aa86259021aad5ffa48e883", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 45940, "pfs": 319.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T02:37:20.833329+00:00", "source_receipt_sha256": "beee693a2fb827ce729f828b770df0ccab8b9de2004892f507a97e9824061319", "signed_final_at": "2026-12-01T02:37:33.111307+00:00", "delivered_ticket_sha256": "8d0e876966f238b8148f46dece962510ad3b49a0c25c983146ab004b6dad2bfc", "settled_ticket_sha256": "1243668892b4e365699cb54066e1b21e86aac8a245b51a5933f337b4e9785a47"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ダイビングキャッチ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 12, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 49.2, "profit_loss": -3050, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 49.2, "tickets": 60, "payout": 2950} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `58cb7a002ffbc632`／Learning State `8918925ddaaa`</sub>
