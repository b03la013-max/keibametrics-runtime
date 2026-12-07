# 2026-12-07 SAG_06 詳細反省（自動・実購入なし）

- 公式着順：6-5-1-11-7（上位3頭 [6, 5, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 6／2着 7／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_06.r2", "ticket_sha256": "aab03aefb6b0af687806eb4d86df323d34fc7c65e44d521d96e4d7482e9c0e5b", "frozen_at": "2026-12-07T16:33:32.421206+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2650／損益 -3350／PFS 44.2%
- 参照：{"final_receipt_sha256": "9d05f5e7e45dda10d622a69b98cfd559e0c5d495e5d36feb496264624a23cb71", "result_receipt_sha256": "86271fce616a039da7ec84540d8bb8eebebc99f87eb5833b384bc1e33d56282c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "186281e21bbb97b39cd8f3d34b569ae0241603c4db091c6287862fd76d7c8123", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 17400, "pfs": 120.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T07:35:39.115126+00:00", "source_receipt_sha256": "56693d287a63cf595e79c2c173a7b8e896a81c3b16e864b21874945d2cab53ac", "signed_final_at": "2026-12-07T07:35:51.392708+00:00", "delivered_ticket_sha256": "fa616b88498b1fe679044cc9c761ab93162eb2753633e0b2c5e20509c0645b56", "settled_ticket_sha256": "9d05f5e7e45dda10d622a69b98cfd559e0c5d495e5d36feb496264624a23cb71"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 6, "SRI-L": 5, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 5, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 44.2, "profit_loss": -3350, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 44.2, "tickets": 60, "payout": 2650} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `31da00f1122e0357`／Learning State `8ab57b8c491f`</sub>
