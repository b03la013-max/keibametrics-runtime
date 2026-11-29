# 2026-11-29 KOC_06 詳細反省（自動・実購入なし）

- 公式着順：2-7-6-8-5（上位3頭 [2, 7, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 150／損益 -550／PFS 21.4%
- 参照：{"revision": "KOC_06.r2", "ticket_sha256": "4f1b98fb18b9c8abdf850da7da66b06bcdc8a27fb891719592cf8fc9fbe00907", "frozen_at": "2026-11-29T17:06:25.358290+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1290／損益 -4710／PFS 21.5%
- 参照：{"final_receipt_sha256": "90ce29915f9a8a08cabfb0420a5e424e693b656cb919be49efd4634fe1a94f55", "result_receipt_sha256": "c0c4946381585246dead0df75ef02fab379d560b8f9f11bc3c9c238ac2750ba1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b77464549e43797e604f468d2d4a9fdb51ba89a229442d1446df5734c67acde0", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1290, "pfs": 9.8}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T08:41:57.743629+00:00", "source_receipt_sha256": "8919a5c3f3f905b307fad7d210bad892334dec9f0c1485c5ae1393598b57d640", "signed_final_at": "2026-11-29T08:42:08.927022+00:00", "delivered_ticket_sha256": "00f81863181d2b8816ba724b456b59188f5cd2904c8350ed8ada4db14a2d0828", "settled_ticket_sha256": "90ce29915f9a8a08cabfb0420a5e424e693b656cb919be49efd4634fe1a94f55"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 7, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 7, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 21.5, "profit_loss": -4710, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 21.5, "tickets": 60, "payout": 1290} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1c20bc5e534509cd`／Learning State `a5e7e489bc79`</sub>
