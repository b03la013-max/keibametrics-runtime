# 2026-12-08 FNB_06 詳細反省（自動・実購入なし）

- 公式着順：1-8-2-6-5（上位3頭 [1, 8, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 7／2着 2／3着 8；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_06.r2", "ticket_sha256": "d2212328b3518f235ce6cae432c1e712f623b99ff38a8d4c3e17b14378ded2cf", "frozen_at": "2026-12-08T16:31:19.642830+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 1／3着 10；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "239d33567fd28be7a61872fa1500a503cf0100b33ca0899dca28e45ee8693c3c", "result_receipt_sha256": "d10b1fa17e02b3a38ffc6e516cb72652a4f5cb87af032edb940296400bfd201f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a59a3d3e9661d3b0885615070e62ba6b151bd8c1a4c7ae269842ec4d1e0a0591", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 18210, "pfs": 116.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T07:32:24.976830+00:00", "source_receipt_sha256": "c00a32a558828b759adb471b35eedbdef96017e71b88b0721e746c60461215f3", "signed_final_at": "2026-12-08T07:32:38.451306+00:00", "delivered_ticket_sha256": "8184e34d8fadf8fbadcab29557edd3598ef44d188b7ea5b1edb4d58672adbee4", "settled_ticket_sha256": "239d33567fd28be7a61872fa1500a503cf0100b33ca0899dca28e45ee8693c3c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 1, "third_pre_rank": 10, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 8, 2], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAIR |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `82e185e4b7d4cfae`／Learning State `4c3b0da84466`</sub>
