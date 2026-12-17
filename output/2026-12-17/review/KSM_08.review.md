# 2026-12-17 KSM_08 詳細反省（自動・実購入なし）

- 公式着順：8-7-1-4-2（上位3頭 [8, 7, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 7；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_08.r2", "ticket_sha256": "ab2c3fdceb7a204e9da361ed8235c8c31f08c79ac86017dff47fe544af93590f", "frozen_at": "2026-12-17T13:58:31.537875+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 250／損益 -2750／PFS 8.3%
- 参照：{"final_receipt_sha256": "455b3d11380ab9caef8ea328c2fe4211c07e9ad97daa23ac7e18825c52d512c4", "result_receipt_sha256": "129692ebabe3be4ae288c3b56f0221f26131cea1b4e76e2e121d4c1c29c8c19b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2963fd1e93cf391c136ad9f3ff7848cc8621e2b5083fffbc6fc4bc2d6356fc2c", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 3260, "pfs": 31.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T05:27:11.909943+00:00", "source_receipt_sha256": "c215d5d8419e87986915afa2e48540c095cfd54c56c29fffe1a6c3b7e3da773d", "signed_final_at": "2026-12-17T05:27:38.909575+00:00", "delivered_ticket_sha256": "e95fd35ebaf8fa1fea2157d0f18286542dd26b96aa9a300f826f73fd83189ba7", "settled_ticket_sha256": "455b3d11380ab9caef8ea328c2fe4211c07e9ad97daa23ac7e18825c52d512c4"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 6, "SRI-L": 4, "T3I-L": 2, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（プロペラシャフト）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 7, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 8.3, "profit_loss": -2750, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 8.3, "tickets": 30, "payout": 250} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `6e2614eab494ecbc`／Learning State `8da13504d428`</sub>
