# 2026-12-24 OHI_05 詳細反省（自動・実購入なし）

- 公式着順：6-2-8-4-1（上位3頭 [6, 2, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 230／損益 -470／PFS 32.9%
- 参照：{"revision": "OHI_05.r2", "ticket_sha256": "716972e46a07f63c80a03ba146a67a25acafb11021e65316bef1fec0e661447c", "frozen_at": "2026-12-24T16:31:06.807682+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 510／損益 -2490／PFS 17.0%
- 参照：{"final_receipt_sha256": "6f50061970cc119914ec0987bf482bff3e2a920e8dbf8a3cea1b8481551b4f9f", "result_receipt_sha256": "3ea65cb1827469242f28ee5f4e71d63e374b2311d506faad49cb7b5f0836a8f6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e5dd0e18b9847f44111f3f2ef47c6852d3524cdb007facc127c2db7a3a972ac7", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 2390, "pfs": 22.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T07:33:15.558144+00:00", "source_receipt_sha256": "eb6e6a50eab6bef323a25c03d71c471071b2d6df678b2a382f9a43952558f287", "signed_final_at": "2026-12-24T07:33:27.485491+00:00", "delivered_ticket_sha256": "acee6c9b03953e151885c66bb3f8cfb9145a0c13b8fc4f2abaf77854fe84ffd4", "settled_ticket_sha256": "6f50061970cc119914ec0987bf482bff3e2a920e8dbf8a3cea1b8481551b4f9f", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 3, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（フェアリービリーヴ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 2, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 17.0, "profit_loss": -2490, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 17.0, "tickets": 30, "payout": 510} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2797623d0fefadb7`／Learning State `3a61b0380a55`</sub>
