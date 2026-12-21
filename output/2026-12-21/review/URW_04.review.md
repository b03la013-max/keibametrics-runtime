# 2026-12-21 URW_04 詳細反省（自動・実購入なし）

- 公式着順：7-1-5-4-2（上位3頭 [7, 1, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 1／2着 6／3着 7；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 340／損益 -360／PFS 48.6%
- 参照：{"revision": "URW_04.r2", "ticket_sha256": "52010a9c1185b643a8ee47d32130d9913b5d3e245c1ca66514b6f19c65f77a83", "frozen_at": "2026-12-21T13:12:08.206294+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 6／2着 7／3着 4；W False・P2 False・P3 True
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "1d93ecfc9a83f96e4def3761ca78b309b166aca6148c165b9b02c3a05cdff803", "result_receipt_sha256": "a5f4859a672b304e31f8aa97714fc2ff7648d860a8e362cd00a2689b7ec6205d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8dab260024bcae6ae6ff9e8f6f78b3dd6e5682956a1277ec0fe7eb5a3d1c5e97", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-21T04:24:32.515597+00:00", "source_receipt_sha256": "b1db2aab9991ee96be876b6cc3ac2a35c79dcf0ed97063e0ef03674c921b249c", "signed_final_at": "2026-12-21T04:24:44.924575+00:00", "delivered_ticket_sha256": "e67a91047c3358205c63be2798399f1fda1ebad05251970bf582faf76a389465", "settled_ticket_sha256": "1d93ecfc9a83f96e4def3761ca78b309b166aca6148c165b9b02c3a05cdff803"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 7, "TPI-L": 6, "SRI-L": 6, "T3I-L": 7, "HPI-L": 1}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 6, "second_pre_rank": 7, "third_pre_rank": 4, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 1, 5], "rescues": ["WINNER_ROLE_RESCUE", "P2_ROLE_RESCUE", "ORDERED_P |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 6, "alternative_signals_that_had_winner_top": ["PAPER ◎ was the winner", "HPI-L ranked the winner #1 | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `4d49e4e789f20ba7`／Learning State `f157f8139e62`</sub>
