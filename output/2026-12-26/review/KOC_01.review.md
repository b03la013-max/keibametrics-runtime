# 2026-12-26 KOC_01 詳細反省（自動・実購入なし）

- 公式着順：4-6-9-7-2（上位3頭 [4, 6, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 8／2着 4／3着 2；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "KOC_01.r2", "ticket_sha256": "802dbd300283fbf5cb7b0bfb0e7c91a005e06c05d1c6c7372f4fc85c17046e06", "frozen_at": "2026-12-26T14:21:38.202887+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 11／2着 6／3着 1；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 720／損益 -5280／PFS 12.0%
- 参照：{"final_receipt_sha256": "f6f86f3a4762086d985db49e22ce299098270213162f9b4365c97e4bcfb61650", "result_receipt_sha256": "bde1abe5e679f92579d3642a7a3aa3f2ef786f19d8e228a586a1ad7635214230", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "36450f922733bf2724f3286acbc4ba673a0e50a07077e34a91e223cb12922b59", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 720, "pfs": 4.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T05:25:01.727869+00:00", "source_receipt_sha256": "d5ec2399b1ff986d0f67e5ac78a0254ddc76d4222ba50f200b2947844ab41456", "signed_final_at": "2026-12-26T05:25:15.533434+00:00", "delivered_ticket_sha256": "bd69eabcb8e15372984249c81cc14ace4f898fa8a0257e19f36a6034558c64a7", "settled_ticket_sha256": "f6f86f3a4762086d985db49e22ce299098270213162f9b4365c97e4bcfb61650", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 8, "TPI-L": 8, "SRI-L": 10, "T3I-L": 11, "HPI-L": 11}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 11, "second_pre_rank": 6, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 6, 9], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": null, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fal |
| CAPITAL | ISSUE | {"pfs": 12.0, "profit_loss": -5280, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 11, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 12.0, "tickets": 60, "payout": 720} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `6a652735582a28c1`／Learning State `0795d630ed20`</sub>
