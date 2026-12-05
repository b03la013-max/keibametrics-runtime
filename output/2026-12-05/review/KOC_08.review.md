# 2026-12-05 KOC_08 詳細反省（自動・実購入なし）

- 公式着順：8-9-5-3-11（上位3頭 [8, 9, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2080／損益 1380／PFS 297.1%
- 参照：{"revision": "KOC_08.r2", "ticket_sha256": "9cd8fcff1214288e70b3d7d8dd064872e49fc744a18001082e0e90cac11862d3", "frozen_at": "2026-12-05T18:05:07.323391+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 8010／損益 2010／PFS 133.5%
- 参照：{"final_receipt_sha256": "2a9ba223982035c561f7719ddfa659ce468a6eade8bc04b5a86c140cda997a64", "result_receipt_sha256": "91380aaf5d7994c264eae9ddfedece9e2b236549853def3ec124d0931c1293a4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "922d3be24cbf6ca9f9169d6156d55c5d24f71fc610fc9d9ad36180a0fcab7372", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 8010, "pfs": 55.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-05T09:07:35.658906+00:00", "source_receipt_sha256": "afeb846c5e919355ac8c4fc08a10c501d7f90ffe2b93c6a1118a8b65d86596f6", "signed_final_at": "2026-12-05T09:07:48.545663+00:00", "delivered_ticket_sha256": "da8270c061a6a973ad489643071663a25b121f6eb99f53ca1d9a48b00f10fded", "settled_ticket_sha256": "2a9ba223982035c561f7719ddfa659ce468a6eade8bc04b5a86c140cda997a64"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 9, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 133.5, "profit_loss": 2010, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `dd3b2f494c8eb0bc`／Learning State `e3ee793cae84`</sub>
