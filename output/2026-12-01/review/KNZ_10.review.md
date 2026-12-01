# 2026-12-01 KNZ_10 詳細反省（自動・実購入なし）

- 公式着順：3-9-1-4-5（上位3頭 [3, 9, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 800／返還 0／払戻 630／損益 -170／PFS 78.8%
- 参照：{"revision": "KNZ_10.r2", "ticket_sha256": "e1efe9b3ff8916c72d16a490013084a0f935b2f5c096653a81a784c7019101ac", "frozen_at": "2026-12-01T18:40:06.046774+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 3170／損益 -2830／PFS 52.8%
- 参照：{"final_receipt_sha256": "e05f9c47ffecb0557745f63afc3a3d48bb1e3fa15d885e945679c345711a334b", "result_receipt_sha256": "3271802c3b8d196c1c5791ca7c484024ae26e316404f5d561023f7a4bdcc5707", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d229949406c0bd2fca4145d38e79719d192bd979a16da193238ae275d2f8a175", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 3170, "pfs": 20.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-01T09:43:08.043397+00:00", "source_receipt_sha256": "01005ff73e015a6a0b42fd64674083e7405a0df25c07c95171c74e2f19c48a28", "signed_final_at": "2026-12-01T09:43:20.647755+00:00", "delivered_ticket_sha256": "8ebb67993574b44baf7f38d9ece2e9c18d42c1cacbf0ceb742747975522b90b8", "settled_ticket_sha256": "e05f9c47ffecb0557745f63afc3a3d48bb1e3fa15d885e945679c345711a334b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（リュウジンオー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 9, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 52.8, "profit_loss": -2830, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 52.8, "tickets": 60, "payout": 3170} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9aacf3e5786f0793`／Learning State `d7296b3be37e`</sub>
