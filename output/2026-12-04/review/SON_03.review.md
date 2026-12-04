# 2026-12-04 SON_03 詳細反省（自動・実購入なし）

- 公式着順：11-10-8-5-6（上位3頭 [11, 10, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 250／損益 -450／PFS 35.7%
- 参照：{"revision": "SON_03.r2", "ticket_sha256": "fc11c8c975e576c8ffc327ab830fdfff71ffd85b72f5d01aa8ee170e70f3bc72", "frozen_at": "2026-12-04T10:55:02.968857+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 410／損益 -5590／PFS 6.8%
- 参照：{"final_receipt_sha256": "7259488911d3b8a5f0e5c7a4aac1aff2922483a0c0168811958715a7d5e92305", "result_receipt_sha256": "b72023a523bd3f02fa039c783b4d9a3ba2269d4525199791fed549089aa11852", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4a29567a5b3cfbe449223fa20b3ca0ab360df8cffb177ffbddfef358958111db", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 410, "pfs": 3.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T02:30:07.325245+00:00", "source_receipt_sha256": "0554372dd338485d2813932fa9fa273d12f54a36616fbde8a97eb359c2a11333", "signed_final_at": "2026-12-04T02:30:19.223865+00:00", "delivered_ticket_sha256": "5cfef5a90a1f0788e646cc98663f9492fb713188a382a567c4074364850767e6", "settled_ticket_sha256": "7259488911d3b8a5f0e5c7a4aac1aff2922483a0c0168811958715a7d5e92305"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 3, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 10, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 6.8, "profit_loss": -5590, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 6.8, "tickets": 60, "payout": 410} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0729369ed9a8bafa`／Learning State `618fdd957a30`</sub>
