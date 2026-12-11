# 2026-12-11 KNZ_08 詳細反省（自動・実購入なし）

- 公式着順：7-6-3-9-2（上位3頭 [7, 6, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 4100／損益 2500／PFS 256.2%
- 参照：{"revision": "KNZ_08.r2", "ticket_sha256": "fafd64289991c7fcc2b4ae0b2ad1d369de3f2b4c7ded9dee9ecd47c6fea50909", "frozen_at": "2026-12-11T18:07:02.934687+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 3050／損益 50／PFS 101.7%
- 参照：{"final_receipt_sha256": "5eb70818a7ddaf220ff2e892346100e4b1df3827c0037d8105d88d90a3c827a7", "result_receipt_sha256": "5d49cf97a7ea839fee80456c16e9e22e67e34d5952cf639764a7f6c3795d006c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e5f8a47005efc2cb200548fe555e0c61a6e77d53836e6b8408e447ede3348391", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3050, "pfs": 23.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T09:10:18.690739+00:00", "source_receipt_sha256": "6c9720eafe4abd156a97c8173f7d45c9a082401a32a2a0c82e3efd1dcf58f29f", "signed_final_at": "2026-12-11T09:10:31.087412+00:00", "delivered_ticket_sha256": "2ce49aec811c73e26daa9f164e5829a855f15e16f4d81a7a05956ca3b7d4ae7c", "settled_ticket_sha256": "5eb70818a7ddaf220ff2e892346100e4b1df3827c0037d8105d88d90a3c827a7"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ベルツリー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 6, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 101.7, "profit_loss": 50, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b47cc0c01315188d`／Learning State `6828c539cf90`</sub>
