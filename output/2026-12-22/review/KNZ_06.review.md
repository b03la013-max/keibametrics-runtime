# 2026-12-22 KNZ_06 詳細反省（自動・実購入なし）

- 公式着順：6-10-2-5-1（上位3頭 [6, 10, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 2970／損益 2170／PFS 371.2%
- 参照：{"revision": "KNZ_06.r2", "ticket_sha256": "42c5f1c704d4f3f30a62630f2b2d9c788e47ddffe61ade555a45ddd69f38010f", "frozen_at": "2026-12-22T14:38:22.809345+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2740／損益 -3260／PFS 45.7%
- 参照：{"final_receipt_sha256": "8750d210d371952a1e29ec66d34afe8f6078dd20803f1fdbd0486587e4cb5406", "result_receipt_sha256": "5b8c6e36e1a1b53eab35f9ff9a9822c824aa6fc0cc71c4d1d8272208f0d65080", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7813f55741e9fa6bfe22792ae1a71abd8b5a6aa81b867a880775a45ad45293d7", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 5910, "pfs": 44.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T05:44:27.535730+00:00", "source_receipt_sha256": "1317586ff324f9239020ab965ee49c82bd669011125721600a93f765b912895e", "signed_final_at": "2026-12-22T05:44:37.122545+00:00", "delivered_ticket_sha256": "0c2401da25e6918790057f20b1559fdcd7ea5f8700fc681a5685b88fb0eaa3ea", "settled_ticket_sha256": "8750d210d371952a1e29ec66d34afe8f6078dd20803f1fdbd0486587e4cb5406"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（コンバットステート）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 45.7, "profit_loss": -3260, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 45.7, "tickets": 60, "payout": 2740} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `04585541cbb24707`／Learning State `f8a42d46aca0`</sub>
