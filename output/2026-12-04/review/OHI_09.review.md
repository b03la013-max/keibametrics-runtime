# 2026-12-04 OHI_09 詳細反省（自動・実購入なし）

- 公式着順：4-8-11-9-1（上位3頭 [4, 8, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 7；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 150／損益 -650／PFS 18.8%
- 参照：{"revision": "OHI_09.r2", "ticket_sha256": "a5f81cea19aa721aad9089a99486deb1e23a68cfc6ba687adf188a30cc2878cd", "frozen_at": "2026-12-04T18:10:02.806277+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 540／損益 -5460／PFS 9.0%
- 参照：{"final_receipt_sha256": "0a48e7d775a1cf44e80ce9f9f56aa44fe808d9835152433727670e076e9ace29", "result_receipt_sha256": "edbd74cbe86643c062801e0b450303ca2357c61937b888b85561ce00a9f1596d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "90d78dc662b3d2b05bd2950846c1fedeb359ca820214e23560d787e16cc2b977", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2550, "pfs": 17.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T09:47:19.545230+00:00", "source_receipt_sha256": "d6abaf31185c415b5e7c1b89570c78eeff992ef96e4d820ed2d63a9e698b1e7f", "signed_final_at": "2026-12-04T09:47:32.240712+00:00", "delivered_ticket_sha256": "42f07b7f1c960880a311bcf94a37b8511f0fb8d1ca3928657ebdda54e50ec973", "settled_ticket_sha256": "0a48e7d775a1cf44e80ce9f9f56aa44fe808d9835152433727670e076e9ace29"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 8, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 9.0, "profit_loss": -5460, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 9.0, "tickets": 60, "payout": 540} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bbb69ee04b271c41`／Learning State `dfccc6753551`</sub>
