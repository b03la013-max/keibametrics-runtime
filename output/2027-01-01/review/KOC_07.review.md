# 2027-01-01 KOC_07 詳細反省（自動・実購入なし）

- 公式着順：1-2-5-7-10（上位3頭 [1, 2, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 3／3着 9；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_07.r2", "ticket_sha256": "66a059a3226c8607a3781984896fda70bbe9a51afa4e5656f8b7b21601ed9609", "frozen_at": "2027-01-01T15:27:17.319969+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 6240／損益 240／PFS 104.0%
- 参照：{"final_receipt_sha256": "7a94daa6013c33dca85db61cacccbb619b21c38168453e7c315f5ec42a28742f", "result_receipt_sha256": "c9f798466c39718a034b1d0ba5f5cccd66ff8db8cded1cfa1ccfbdac8a263fcb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "443addbfc797da4c2f970511455fcd1b6482e197b7e72299302edb952840edf4", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 161230, "pfs": 1119.7}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T06:29:07.024932+00:00", "source_receipt_sha256": "b9deb93a2612422324cddf07e39c2ce0d6ee26ad2976d40efc7f44a744c5aa38", "signed_final_at": "2027-01-01T06:29:15.936512+00:00", "delivered_ticket_sha256": "b6a7e23933540b6d812f7a1959eaa0144a7aaf39063f037bfe702da2e90aeccb", "settled_ticket_sha256": "7a94daa6013c33dca85db61cacccbb619b21c38168453e7c315f5ec42a28742f", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [8]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 2, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 104.0, "profit_loss": 240, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4142f2cb03f1915f`／Learning State `b690c1a13e9f`</sub>
