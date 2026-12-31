# 2026-12-31 KOC_11 詳細反省（自動・実購入なし）

- 公式着順：6-8-2-7-4（上位3頭 [6, 8, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 0／払戻 250／損益 -550／PFS 31.2%
- 参照：{"revision": "KOC_11.r2", "ticket_sha256": "5c0262a9423fd18fdec2908550b8806bd0a85a10654492987b97f6a72962dea0", "frozen_at": "2026-12-31T18:32:16.132892+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6900／損益 900／PFS 115.0%
- 参照：{"final_receipt_sha256": "da7310aeb9fb686ad059baf1d35d4853b3a273462a6b192e9d628a459e838570", "result_receipt_sha256": "980bcf007de65fce6a32ca264b7fca18f2ef76e7d6c0d94e25f5f40ecfbc80f7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b2c1ffb3e94cd4b51ba3e8837cac88339df22f8f8074e43c97219c2b2975519a", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 6900, "pfs": 76.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T09:47:52.966025+00:00", "source_receipt_sha256": "bde9e7388705ed8c87665bb92288a70ef0426b5c581813831dd5b0ae76542741", "signed_final_at": "2026-12-31T09:47:59.426965+00:00", "delivered_ticket_sha256": "f64ae1012a30901079fbb3ae5c14f4f10d6efe32680a96dd555f1da9ee889001", "settled_ticket_sha256": "da7310aeb9fb686ad059baf1d35d4853b3a273462a6b192e9d628a459e838570", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [1]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ロードレイライン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 8, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 115.0, "profit_loss": 900, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `59e41c107aa99e61`／Learning State `3f78fd02e4d1`</sub>
