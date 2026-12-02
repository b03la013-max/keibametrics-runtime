# 2026-12-02 SON_07 詳細反省（自動・実購入なし）

- 公式着順：9-3-8-6-5（上位3頭 [9, 3, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 9；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 120／損益 -580／PFS 17.1%
- 参照：{"revision": "SON_07.r2", "ticket_sha256": "9b586cc980d9ee9055fae87a914d4bfad673c54a1a4f756585c6d1b9b3642af5", "frozen_at": "2026-12-02T12:55:07.553813+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 9；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 220／損益 -5780／PFS 3.7%
- 参照：{"final_receipt_sha256": "643724ffe0d4720c616f94580787ed3480ec43d2d2ed1a720560bef58f207fe9", "result_receipt_sha256": "92e2b7f1e3d5cfb288c56636720e8b0f84690c4a7e9a1f18126e0647247deb68", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "be58e2575ee289c24ad690e372712964d1896f4938155c8fa83ce529b7dc8430", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 12380, "pfs": 103.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-02T04:30:08.126352+00:00", "source_receipt_sha256": "37ad48b18638cd376b05492869c68f6b2245ad90d8f30d86f32f76485398590b", "signed_final_at": "2026-12-02T04:30:18.754055+00:00", "delivered_ticket_sha256": "5926a14f24f91fb8c17bbbc9fe4f7b79e0cd77e3ec071bcc842f54e1713512da", "settled_ticket_sha256": "643724ffe0d4720c616f94580787ed3480ec43d2d2ed1a720560bef58f207fe9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 2, "T3I-L": 6, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スマートクイーン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 3, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "ORDERED_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 3.7, "profit_loss": -5780, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 3.7, "tickets": 60, "payout": 220} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `2b5fcfccee664609`／Learning State `5d0c23d846fd`</sub>
