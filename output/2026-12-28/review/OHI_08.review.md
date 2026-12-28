# 2026-12-28 OHI_08 詳細反省（自動・実購入なし）

- 公式着順：13-12-8-3-4（上位3頭 [13, 12, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 7；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_08.r2", "ticket_sha256": "3bcb1f4b07c44bfe0101b1686813644016b919ad9e7546cd5648528d7cca4f5d", "frozen_at": "2026-12-28T19:00:41.751969+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 3820／損益 -2180／PFS 63.7%
- 参照：{"final_receipt_sha256": "848b676d6cf59226ffe8619ccdbb120bbe39376ccfd6c9b6e8f80f589d9d1f5f", "result_receipt_sha256": "dc0a9ea7918b1ada4126607a6aae93e45541f8b92ee7839e27b717fea0ff3696", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3fcef99e3dac65dfa032300421d1e451f99f1e203812e1a8161a999519d65e7e", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 3820, "pfs": 21.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-28T10:02:53.598908+00:00", "source_receipt_sha256": "4e69915473f8120c0d131c5f7d990f0a735231ecbecda74224251febc8f871e5", "signed_final_at": "2026-12-28T10:03:10.613297+00:00", "delivered_ticket_sha256": "7d0b029e3bd4068a38ab79bf35109f9090c4ea5d695125d49b7ebde20f8df567", "settled_ticket_sha256": "848b676d6cf59226ffe8619ccdbb120bbe39376ccfd6c9b6e8f80f589d9d1f5f", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [1]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ランプロン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [13, 12, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 63.7, "profit_loss": -2180, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 63.7, "tickets": 60, "payout": 3820} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `58007df7230cf044`／Learning State `32cb34a2fd3f`</sub>
