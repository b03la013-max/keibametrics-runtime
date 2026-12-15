# 2026-12-15 KNZ_02 詳細反省（自動・実購入なし）

- 公式着順：4-6-3-2-8（上位3頭 [4, 6, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1960／損益 1260／PFS 280.0%
- 参照：{"revision": "KNZ_02.r2", "ticket_sha256": "45a63e8db8dbad396d9bb72305b0bfda88b2aca312923d51914539f523c1ad9c", "frozen_at": "2026-12-15T14:02:10.809155+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 9680／損益 6680／PFS 322.7%
- 参照：{"final_receipt_sha256": "e9568fd46fdf35b56e21802c79b8fbe3acc6dc39d1bd3d7cc7ae9a6ba441d764", "result_receipt_sha256": "01ca12e23675e289ea83cc675a4e8f0db626a5d1e54197bc86537974652a4ee4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8b60287d12a646351e0cd12e452a789f739dd184f874950c6efe627014808a3c", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 9680, "pfs": 92.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T05:07:24.986854+00:00", "source_receipt_sha256": "97c13e8eee180f25d30b635d2c52854dd830e50699f7ce29cffd99cea708c5ee", "signed_final_at": "2026-12-15T05:07:36.774907+00:00", "delivered_ticket_sha256": "4a945300b302e0581eb40094f0bfdba532205b6c47840234b960560f547ccf75", "settled_ticket_sha256": "e9568fd46fdf35b56e21802c79b8fbe3acc6dc39d1bd3d7cc7ae9a6ba441d764"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 7, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 6, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 322.7, "profit_loss": 6680, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `94804bb1f6c0a824`／Learning State `b3f31a7e4402`</sub>
