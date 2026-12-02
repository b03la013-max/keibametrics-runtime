# 2026-12-02 SON_06 詳細反省（自動・実購入なし）

- 公式着順：11-3-4-7-8（上位3頭 [11, 3, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 12；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 270／損益 -430／PFS 38.6%
- 参照：{"revision": "SON_06.r2", "ticket_sha256": "3881cfcbf7200e802188f6e015ac0451f6e5ff3b3b9dc46e1fe1331f69a495b3", "frozen_at": "2026-12-02T12:25:14.760882+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 3510／損益 -2490／PFS 58.5%
- 参照：{"final_receipt_sha256": "f933372fd59f0cc9b844d74feb23a985e1c0ab3b7c19977f68155aa9dd82b939", "result_receipt_sha256": "2be5d45618c2e556f5d6dd3d74894b89ab0912ad5591c958ba8154ce51825fa4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f70dd9e8ed86ec5cd809d800bf3d366cfbef06ce863a4cc19df4685a8d2edfd9", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 3510, "pfs": 22.5}, "effective_revision": "REVISION_2", "source_at": "2026-12-02T04:00:02.334774+00:00", "source_receipt_sha256": "fcf0290e6cc2ed20bc62182fe9e21eb76981403f750e27775a76388f2bfad4c9", "signed_final_at": "2026-12-02T04:00:15.079281+00:00", "delivered_ticket_sha256": "e07128cdd885de48e22e4d8076a5762d74bb47797067ef24d5497d6a84cbec89", "settled_ticket_sha256": "f933372fd59f0cc9b844d74feb23a985e1c0ab3b7c19977f68155aa9dd82b939"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 3, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 58.5, "profit_loss": -2490, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 58.5, "tickets": 60, "payout": 3510} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ec3c36ddf9cfba1b`／Learning State `f18ad6a8f7a9`</sub>
