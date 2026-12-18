# 2026-12-18 KSM_05 詳細反省（自動・実購入なし）

- 公式着順：2-5-4-8-6（上位3頭 [2, 5, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 340／損益 -360／PFS 48.6%
- 参照：{"revision": "KSM_05.r2", "ticket_sha256": "3db5c278b2cfe7033f3ee5d59f4ccc3e3158c4bdc44216aafa000164960f86b2", "frozen_at": "2026-12-18T11:47:26.278128+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4100／損益 -1900／PFS 68.3%
- 参照：{"final_receipt_sha256": "da6d9147da55fbcac668d103da5f8c60785c6c2e8863a86ee5ffcf2439a3cbce", "result_receipt_sha256": "eb2ddad83216332759c055f0e7f61c16f275e2bf8b2206f8596cfa847a4a0c85", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ef9cbf5dd517796e71d11b20ab5c523e58c6aeb804e3319a7910ea924bd60c3a", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 4100, "pfs": 39.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T03:17:08.760371+00:00", "source_receipt_sha256": "c331bdb8e85712e16a9644ac0dc14eaa94ac9d480a5a360631bf82044c7c9721", "signed_final_at": "2026-12-18T03:17:21.150070+00:00", "delivered_ticket_sha256": "2472f4caa358ca3d6281398738ce28a8f5d4c5344277697b93360d03476d6cec", "settled_ticket_sha256": "da6d9147da55fbcac668d103da5f8c60785c6c2e8863a86ee5ffcf2439a3cbce"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 1, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 68.3, "profit_loss": -1900, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 68.3, "tickets": 60, "payout": 4100} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cfcb48192b0d4ab9`／Learning State `e3d0e4cb73a0`</sub>
