# 2026-12-14 KAW_12 詳細反省（自動・実購入なし）

- 公式着順：7-5-1-8-9（上位3頭 [7, 5, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 8／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 240／損益 -460／PFS 34.3%
- 参照：{"revision": "KAW_12.r2", "ticket_sha256": "f2225f45405a36c221a49beaaa63ce31b7566605d3ea3a542f0a70827c0c2c35", "frozen_at": "2026-12-14T20:08:25.373707+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 9780／損益 6780／PFS 326.0%
- 参照：{"final_receipt_sha256": "3b5ccb1e6a2172af6481b97fae7cc944b88f9485e46f19ae90c120c51dcdd8b2", "result_receipt_sha256": "84f66950b7cffcc2321d95e8af5ba369ccfd6b238865c58b3d0caba9e476c295", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "06a27aff302c41ff6b25465ba67e240cf4400c9c3e19c34915736a3bb28bd096", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 9780, "pfs": 81.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T11:13:42.843246+00:00", "source_receipt_sha256": "27c3d2481fecb47d02f336a243dc761ea3f4892c0916f021eac653e433251c97", "signed_final_at": "2026-12-14T11:13:56.145997+00:00", "delivered_ticket_sha256": "e73c519e696720bba472e1c90c286f309327ab411fa9523ac6163d27b43642d3", "settled_ticket_sha256": "3b5ccb1e6a2172af6481b97fae7cc944b88f9485e46f19ae90c120c51dcdd8b2"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 5, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 326.0, "profit_loss": 6780, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `dd0e2f2850601724`／Learning State `461a94aecda1`</sub>
