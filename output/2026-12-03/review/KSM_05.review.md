# 2026-12-03 KSM_05 詳細反省（自動・実購入なし）

- 公式着順：11-4-3-7-10（上位3頭 [11, 4, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 4110／損益 3410／PFS 587.1%
- 参照：{"revision": "KSM_05.r2", "ticket_sha256": "e2ea998f630fb3a73418332415414c22977e6356704246724ff95274fe1ab1ec", "frozen_at": "2026-12-03T11:45:16.901986+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 8320／損益 2320／PFS 138.7%
- 参照：{"final_receipt_sha256": "d0767389a2a2bdd6274a6171120bd3f72d7d4bb9de338d6b7dee707ab4cda811", "result_receipt_sha256": "e9c97c01223c55f8f9da878e9071543f552d88c1b2ef682e5c49509c746b9610", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "73d021e31287b968253be92a860974e5fd7380ec38d409839dac1069b46be125", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 8320, "pfs": 53.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T03:20:05.479183+00:00", "source_receipt_sha256": "d0022c0c2ac6ff495fe47c4f76baa6180a96f55a07a4123c88052a8c73100ab6", "signed_final_at": "2026-12-03T03:20:18.209810+00:00", "delivered_ticket_sha256": "32159669058850d1fa312fd6df38cba18dc66d63859ea5fa99696b8df6f7c9a8", "settled_ticket_sha256": "d0767389a2a2bdd6274a6171120bd3f72d7d4bb9de338d6b7dee707ab4cda811"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 4, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 138.7, "profit_loss": 2320, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7d7b5e7ad7519aba`／Learning State `1af6287ad8e5`</sub>
