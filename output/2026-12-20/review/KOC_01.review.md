# 2026-12-20 KOC_01 詳細反省（自動・実購入なし）

- 公式着順：6-5-4-3-2（上位3頭 [6, 5, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1140／損益 -460／PFS 71.2%
- 参照：{"revision": "KOC_01.r2", "ticket_sha256": "49c3ae18c07cbe84aed52b695768089a540ecf388e1e883a612068c98d1daf69", "frozen_at": "2026-12-20T14:51:16.506017+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2880／損益 -3120／PFS 48.0%
- 参照：{"final_receipt_sha256": "bae364da8caef32dc16cc3a7c6166efe5358de5fb7d6c7cd73254da674769cf6", "result_receipt_sha256": "767b2bfdbff64a1827005167666285c77feeb470bc080ffddfd9f5e1bedb199a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f89fed7a3c803ed47dfa036a658cbba2e8095741e4a57ecc1a505b6b2fb0d7d3", "signed_final_ticket_count": 75, "signed_final_total_investment": 7500, "signed_final_settlement": {"invest": 7500, "refund": 0, "effective_invest": 7500, "payout": 2880, "pfs": 38.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-20T05:55:31.179716+00:00", "source_receipt_sha256": "6ccc46cbd9d5f18466ea63e9644afc47db044feb6bf25c9c25ab287ef7cc090e", "signed_final_at": "2026-12-20T05:55:43.266862+00:00", "delivered_ticket_sha256": "e63101a1c9c8d86a26f1302b98ee70202ccabecd1aa5e2399f667b05df3bf3bd", "settled_ticket_sha256": "bae364da8caef32dc16cc3a7c6166efe5358de5fb7d6c7cd73254da674769cf6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 48.0, "profit_loss": -3120, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 48.0, "tickets": 60, "payout": 2880} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8ebbf02fb96b8321`／Learning State `d55125aac8cd`</sub>
