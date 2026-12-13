# 2026-12-13 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：9-3-6-8-10（上位3頭 [9, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 980／損益 280／PFS 140.0%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "12b622d2c6da9dd98e04c9ad631e2d3e73d03b1bfa214e33075963661afa6008", "frozen_at": "2026-12-13T17:01:10.021092+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 10730／損益 7730／PFS 357.7%
- 参照：{"final_receipt_sha256": "9d587176e2c1e812a25fc932d4feb995173df275c236aedc142552ed99d9823d", "result_receipt_sha256": "51f64f10a3ab411affa5cecbcd449bc65e6ac6191c02863338e92a9a47239d13", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4179f1e4be3a33964e0df41e8d82fc0dc45e87a5bb2c2848fa73e9ff2c0fbdc4", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 10730, "pfs": 74.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T08:09:52.431465+00:00", "source_receipt_sha256": "7ff051fe0c4d4052db7f7f81d78c63f6a1ea2bc67afd041e0f4ba07eff3c15a7", "signed_final_at": "2026-12-13T08:10:06.027278+00:00", "delivered_ticket_sha256": "0b6736482a1f71183eb3755e3f539b91af15de2596e83762e7775fa44752a607", "settled_ticket_sha256": "9d587176e2c1e812a25fc932d4feb995173df275c236aedc142552ed99d9823d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ブルーメリー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 3, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 357.7, "profit_loss": 7730, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `66eb5fe8a44e85c4`／Learning State `ad2cc60dcaa3`</sub>
