# 2026-12-09 FNB_10 詳細反省（自動・実購入なし）

- 公式着順：11-4-2-5-3（上位3頭 [11, 4, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2660／損益 1960／PFS 380.0%
- 参照：{"revision": "FNB_10.r2", "ticket_sha256": "7b9222e51cfd3d3003353dbffc20dcdb9b9d39fd6c994af429dd0bc31110db7d", "frozen_at": "2026-12-09T18:41:31.525570+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 9770／損益 3770／PFS 162.8%
- 参照：{"final_receipt_sha256": "1c26e35938f6c22ddd9e8e756e18234dab8b40fc2fa76d95289ae8adfa67ac18", "result_receipt_sha256": "b381fe941cf153ed0cd4cbab81bdf31a26d4826d2843d53dcbbc42c1ca7b70f7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fd0aa1800d535f6d5c20f27f26111c891000e22e0e800c202fca84804fadb390", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 9770, "pfs": 62.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T09:43:48.460294+00:00", "source_receipt_sha256": "b82474c86d2893650cc6428cc11a027a8dee9ba303773f72435c76c6ece9bd90", "signed_final_at": "2026-12-09T09:44:01.886708+00:00", "delivered_ticket_sha256": "6ad96486e5df700c55ba6388d116f4a421c1e0014ee12be7260580a87ed0f617", "settled_ticket_sha256": "1c26e35938f6c22ddd9e8e756e18234dab8b40fc2fa76d95289ae8adfa67ac18"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 4, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 162.8, "profit_loss": 3770, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `90ab0d6792921437`／Learning State `901574708a2c`</sub>
