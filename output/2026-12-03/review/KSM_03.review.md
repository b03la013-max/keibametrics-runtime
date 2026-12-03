# 2026-12-03 KSM_03 詳細反省（自動・実購入なし）

- 公式着順：3-8-6-4-1（上位3頭 [3, 8, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 820／損益 120／PFS 117.1%
- 参照：{"revision": "KSM_03.r2", "ticket_sha256": "2fbf94810d87ad90709765b44c89013db9afb3667f954115590962e56048d548", "frozen_at": "2026-12-03T10:45:03.132153+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6970／損益 970／PFS 116.2%
- 参照：{"final_receipt_sha256": "691005b0ab6a4212137c669055af092f06793179593dcb0294b7f6eada67585d", "result_receipt_sha256": "412a827bd2eb1468917f12bfcde987646fffb041543fd58168ac77916d5bb5bc", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bf67eb0d19d44d09dd0f0c84f32d106cbf755eafb5e3c87348e954977a4b0f8f", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 6970, "pfs": 66.4}, "effective_revision": "REVISION_2", "source_at": "2026-12-03T02:20:07.554327+00:00", "source_receipt_sha256": "aa127515ff921147c588fc5554e9a1a2784dd709562c9ab4027f132cb30fab69", "signed_final_at": "2026-12-03T02:20:18.039766+00:00", "delivered_ticket_sha256": "e580006ffc8a13188bc26548ffec289088b3a305a956460467b1dded4b3cf92a", "settled_ticket_sha256": "691005b0ab6a4212137c669055af092f06793179593dcb0294b7f6eada67585d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 8, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 116.2, "profit_loss": 970, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8ce3d1f62e9ec98b`／Learning State `09ed5752a6c6`</sub>
