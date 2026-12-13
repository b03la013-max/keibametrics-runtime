# 2026-12-13 KOC_06 詳細反省（自動・実購入なし）

- 公式着順：8-7-6-1-5（上位3頭 [8, 7, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 3／2着 2／3着 7；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_06.r2", "ticket_sha256": "0bc72a21fdad5a19d5806ed2d53b785a1097b70f4a55c7d5e5e1b4ba598f414a", "frozen_at": "2026-12-13T16:53:13.789539+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 1／3着 8；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "03ef9a6c9f174d75ddab524458277af6be30e95ab2c4cf9996c008ab478692bf", "result_receipt_sha256": "cfb060a82af2aa5c04626f4eaf3f94e1bef0f5b393f53a200219b3977b214bdc", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6fae5d840a5c0671c39765fa22c83151a17ee40903d395ebf713a9325eee7a65", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T08:01:11.655997+00:00", "source_receipt_sha256": "a5d47536e0dbfd3f0f47a9366353f1a993d01a904cd6cdc806500a9cd4eab32a", "signed_final_at": "2026-12-13T08:01:21.430652+00:00", "delivered_ticket_sha256": "83ebdc968ce2f94c2324b3d2190c5a901dbe1cbb692c10af365db271940b3ec3", "settled_ticket_sha256": "03ef9a6c9f174d75ddab524458277af6be30e95ab2c4cf9996c008ab478692bf"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 5, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 1, "third_pre_rank": 8, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 7, 6], "rescues": ["WINNER_ROLE_RESCUE", "ORDERED_PAIR_RESCUE"], "sup |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": ["HPI-L ranked the winner #1"]} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a1780138deac7c71`／Learning State `d4d9b2bd371f`</sub>
