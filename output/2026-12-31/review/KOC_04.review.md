# 2026-12-31 KOC_04 詳細反省（自動・実購入なし）

- 公式着順：5-7-2-4-6（上位3頭 [5, 7, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 0／払戻 1460／損益 660／PFS 182.5%
- 参照：{"revision": "KOC_04.r2", "ticket_sha256": "6601b0c0438b1c44314a3e53655ef4b9d2f5aa7914e64849dd66a60283b3224c", "frozen_at": "2026-12-31T14:33:09.009087+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 690／損益 -5310／PFS 11.5%
- 参照：{"final_receipt_sha256": "051792a1366de2bbd4880fd8e00699b30565bc0b93073eb614d42655b844d0df", "result_receipt_sha256": "2402f8ea10b5f3544f3398452bbccb275ea4f97cb601f9172772abba8c7b2c2b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "56fdeb74cbbb2f429e756d5134505b09a38b8ffe3a1a5a8a2b06c7891caf6398", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 8640, "pfs": 82.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T05:39:15.244219+00:00", "source_receipt_sha256": "d54f30ee4942e4b8c22897252c7a25a8c56bdaa23f54e2642b7664481b294ccc", "signed_final_at": "2026-12-31T05:39:21.900196+00:00", "delivered_ticket_sha256": "e59bc5bed5f659ada04f8689b5186f87dce99941e4708b71b13eb89340a5d9ad", "settled_ticket_sha256": "051792a1366de2bbd4880fd8e00699b30565bc0b93073eb614d42655b844d0df", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 2, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 7, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 11.5, "profit_loss": -5310, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 11.5, "tickets": 60, "payout": 690} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1fc62d50281645ac`／Learning State `85a4b4485b79`</sub>
