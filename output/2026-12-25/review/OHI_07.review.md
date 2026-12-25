# 2026-12-25 OHI_07 詳細反省（自動・実購入なし）

- 公式着順：5-3-12-7-14（上位3頭 [5, 3, 12]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 7／2着 12／3着 9；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_07.r2", "ticket_sha256": "ef17f8b47f7724196b0a83eae0f7395617d1e2d4bf1af453623dd5ec2f4f14f7", "frozen_at": "2026-12-25T17:43:23.584160+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 13／3着 6；W True・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "8783a2c6f65a79f56b4ae7543093d63ba1b5646a649b2e296791e34befffe1a1", "result_receipt_sha256": "237e4ce0fbb3125e7d4455864f9d3598f9ac0dc7787cd49e457423c2fd156f0e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "94b659401444d48c5e4a96cfa9f0623fe179f7ae34d713e7cf51248f073fd64f", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 16960, "pfs": 94.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T08:45:06.116818+00:00", "source_receipt_sha256": "70b34169e63c9c156a9b1e39bd74a2c5fb30a69f5aa1112ebde2ade20c2cb72c", "signed_final_at": "2026-12-25T08:45:18.185144+00:00", "delivered_ticket_sha256": "574250264132bf449d0508cbba8883845514a8de0fa24b655c3dadc41c03cf51", "settled_ticket_sha256": "8783a2c6f65a79f56b4ae7543093d63ba1b5646a649b2e296791e34befffe1a1", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 1, "HPI-L": 5}, "ruled_neutral_share": 0.002} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 3, "second_pre_rank": 13, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 3, 12], "rescues": ["P2_ROLE_RESCUE"], "supports": ["WINNER_ROLE_CONF |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 13} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `007c68936f863d9d`／Learning State `3a0d8a0e673f`</sub>
