# 2027-01-02 SON_06 詳細反省（自動・実購入なし）

- 公式着順：6-10-8-4-1（上位3頭 [6, 10, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 9／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_06.r2", "ticket_sha256": "d1b235ff65d69c37767b83415c8cb95d5cee0ddbf6933ca94290d7f50f5b3c69", "frozen_at": "2027-01-02T12:42:24.983059+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 4500／損益 -1500／PFS 75.0%
- 参照：{"final_receipt_sha256": "0778643f05846db6ee5253064ae5bd52f1ec1cbc0720faaadb4210279f2891ee", "result_receipt_sha256": "6174fd7ce6e111c869a9bfc64a6f67e19a9df78efdeee44515bdc3c20601a54f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "929982030982b75bd243cdb7d0a15606e25f42af80d82d98f75a037a4bc559ff", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 13910, "pfs": 89.2}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T03:48:12.384702+00:00", "source_receipt_sha256": "2ba40f3df64237cb18225e311b25aa7209b3d5de41995fb6a71098a165c7814b", "signed_final_at": "2027-01-02T03:48:26.788290+00:00", "delivered_ticket_sha256": "a0be75e7370881418e17a39159eac7fa1e3cad8da8c466fa7d482e07d976c256", "settled_ticket_sha256": "0778643f05846db6ee5253064ae5bd52f1ec1cbc0720faaadb4210279f2891ee", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 4, "SRI-L": 5, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 8], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 75.0, "profit_loss": -1500, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 75.0, "tickets": 60, "payout": 4500} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2b5e98176aa7e9da`／Learning State `35c816177faf`</sub>
