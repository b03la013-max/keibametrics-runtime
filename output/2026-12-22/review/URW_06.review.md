# 2026-12-22 URW_06 詳細反省（自動・実購入なし）

- 公式着順：9-6-5-11-2（上位3頭 [9, 6, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 True
- 投資 800／返還 0／払戻 1110／損益 310／PFS 138.8%
- 参照：{"revision": "URW_06.r2", "ticket_sha256": "e904aca50152f2f1b1be13fecf9b1bf51f982e51f6956c4954363db2c8aebef8", "frozen_at": "2026-12-22T14:12:23.339908+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1810／損益 -4190／PFS 30.2%
- 参照：{"final_receipt_sha256": "2f1acbcfce900f9bf732d79a80826d0eed4d442ccc227defcffaec7d07a68440", "result_receipt_sha256": "f7bda624029a272764861a3146a662cb10d0247c5dd9efa77e28f9e45257c141", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "06a3cf0f5e346886314e9c8e177ed38be42e08e3b4a1577ce9a67ce2b856dd6a", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 7010, "pfs": 44.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T05:14:32.843113+00:00", "source_receipt_sha256": "a8db361960ce2bb88b4c4e1751659e2edced9dd78945b2e5c52a2ee8c3694a0c", "signed_final_at": "2026-12-22T05:14:46.738896+00:00", "delivered_ticket_sha256": "5496a36614c19adb3f3725e22e4c25b096d1a8ac64605127ceefdf4c28a8a54d", "settled_ticket_sha256": "2f1acbcfce900f9bf732d79a80826d0eed4d442ccc227defcffaec7d07a68440"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 1, "SRI-L": 2, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 6, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 30.2, "profit_loss": -4190, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 30.2, "tickets": 60, "payout": 1810} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `adbbbfceb2e699a2`／Learning State `8a44d06129cf`</sub>
