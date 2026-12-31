# 2026-12-31 MIZ_08 詳細反省（自動・実購入なし）

- 公式着順：2-12-4-6-3（上位3頭 [2, 12, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 10；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_08.r2", "ticket_sha256": "cf73978f785869b191ca053c89d069422a4d82646b2907c43d66490a5ad7ba94", "frozen_at": "2026-12-31T13:57:19.674038+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 9；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1430／損益 -4570／PFS 23.8%
- 参照：{"final_receipt_sha256": "01a53a8f0b8570f187522d1aab3abfc2bd6b9dd4718b599c9bf479b84272267f", "result_receipt_sha256": "86b5798f82935d60b8bb34a8868e0737459b87e4c3780f3945b01b4696587d15", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c06cc08b5f468281776c71c16a46500be2b17ac211e5195f4c2f8da7ae2b7a96", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 8740, "pfs": 56.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T04:59:23.917496+00:00", "source_receipt_sha256": "5ebb25e1811a88084162e9d087c64365fe05fdbf7f3cdaa1a21f0f4339d9c2c3", "signed_final_at": "2026-12-31T04:59:33.256289+00:00", "delivered_ticket_sha256": "de530487e07190216824fd322079dcb1273dc12fb95023aa4400cc410c7429b2", "settled_ticket_sha256": "01a53a8f0b8570f187522d1aab3abfc2bd6b9dd4718b599c9bf479b84272267f", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ユウユウコラソン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 12, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 23.8, "profit_loss": -4570, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.8, "tickets": 60, "payout": 1430} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b1190bdd4d62fee7`／Learning State `0c172d8c2f6d`</sub>
