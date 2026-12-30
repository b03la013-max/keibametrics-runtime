# 2026-12-30 MIZ_08 詳細反省（自動・実購入なし）

- 公式着順：6-9-10-4-1（上位3頭 [6, 9, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 4／3着 6；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_08.r2", "ticket_sha256": "b670c3c83070527846d4fac68e669312ca7212b0a133a1027c87ab244698cc62", "frozen_at": "2026-12-30T13:57:23.459160+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 25100／損益 19100／PFS 418.3%
- 参照：{"final_receipt_sha256": "9bc3cf799f35bf40584f00a3926b89a143a4141629385b1584fe5c212a0993e3", "result_receipt_sha256": "a92723f67b1179e30740dfb6b61482a1e3a4b43d0bcb7f1a7c230f5232370f02", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e1f0ffe659a4a2b4a6759acac486ba83ab15ea61c29a2dd72663be71d8b5542a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 19360, "pfs": 134.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T05:05:05.752179+00:00", "source_receipt_sha256": "e553cd5c3776f09068149d87ced3fb121f86b9f966d25165ec1d9a3688426c91", "signed_final_at": "2026-12-30T05:05:14.755479+00:00", "delivered_ticket_sha256": "cd47da12f2898659f4eef8342ded77bfd62b9934bc4bb1f3cf01a2ce9863cb01", "settled_ticket_sha256": "9bc3cf799f35bf40584f00a3926b89a143a4141629385b1584fe5c212a0993e3", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 6, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（モーニングタンポポ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 9, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 418.3, "profit_loss": 19100, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `31c85052f2b539f9`／Learning State `b2eaea7e4ed5`</sub>
