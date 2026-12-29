# 2026-12-29 MIZ_10 詳細反省（自動・実購入なし）

- 公式着順：4-8-5-11-6（上位3頭 [4, 8, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2990／損益 2290／PFS 427.1%
- 参照：{"revision": "MIZ_10.r2", "ticket_sha256": "b1c446a51e2a9381504aa6489d78b0e548e52f389c4eb39176abf45e1c38af03", "frozen_at": "2026-12-29T15:27:20.267621+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 31190／損益 25190／PFS 519.8%
- 参照：{"final_receipt_sha256": "40946603b65ac7da7789ae214fa4f12aaad2d7f03cb7b4c0a5f3d7d3da63b739", "result_receipt_sha256": "5c6951c7a0e15ccd1ebe87ac0594b4a1c8444ae0af73a52b90b6107684652834", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "8582926e6069a838292d034d2a6ad5c1afef94099e02a0f915ecd465af3d297a", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 31190, "pfs": 199.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T06:36:27.099063+00:00", "source_receipt_sha256": "e07c1936db1ac062bd086ee252461f7534c2287203d41e1ff01183163aa5c379", "signed_final_at": "2026-12-29T06:36:39.747867+00:00", "delivered_ticket_sha256": "921d366055eb23c44c1fbfa9255f95681cb8c26d6995e4d08ca4c3f3c2546125", "settled_ticket_sha256": "40946603b65ac7da7789ae214fa4f12aaad2d7f03cb7b4c0a5f3d7d3da63b739", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 5, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 8, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 519.8, "profit_loss": 25190, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1701c0181424121f`／Learning State `0e1ed8b82dee`</sub>
