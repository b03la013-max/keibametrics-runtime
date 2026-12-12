# 2026-12-12 SAG_11 詳細反省（自動・実購入なし）

- 公式着順：1-7-8-5-2（上位3頭 [1, 7, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 430／損益 -270／PFS 61.4%
- 参照：{"revision": "SAG_11.r2", "ticket_sha256": "465c8a3594f96a2e7862644596ad9bb888d0cf9736eadb2eb25f6a551a8f5599", "frozen_at": "2026-12-12T19:26:27.446902+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1360／損益 -1640／PFS 45.3%
- 参照：{"final_receipt_sha256": "bcccfed704658a02b0efa1927134e8d0150dc5ede291105945ad1cfb999f83ec", "result_receipt_sha256": "7dd816d9e0d1de5b133208d0aeedbc3e3288d466319121a83f2d7d6972b603c4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bb43584a7446facfa400cb3dc0784a56117bf13ccaa3e86f9f066311f45a0f7e", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 11070, "pfs": 92.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-12T10:29:11.927351+00:00", "source_receipt_sha256": "5f9af9b171a4097d14138c09fee3cb64ab570efba27ac9d13dd43561fb02792f", "signed_final_at": "2026-12-12T10:29:23.640136+00:00", "delivered_ticket_sha256": "c5899fbe1201e392967c619ce8ac787d56a57e9e86b1ae48bdfb1c7f649c3de2", "settled_ticket_sha256": "bcccfed704658a02b0efa1927134e8d0150dc5ede291105945ad1cfb999f83ec"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（テイエムランウェイ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 45.3, "profit_loss": -1640, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 45.3, "tickets": 30, "payout": 1360} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5030e9d6e9639372`／Learning State `0bb7cf7ae723`</sub>
