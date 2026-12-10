# 2026-12-10 NGY_03 詳細反省（自動・実購入なし）

- 公式着順：1-7-8-5-2（上位3頭 [1, 7, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1110／損益 410／PFS 158.6%
- 参照：{"revision": "NGY_03.r2", "ticket_sha256": "d6212ba1bc09e8fba79838ab3fb9a04439101d365a1538ed62f716f82912fd6f", "frozen_at": "2026-12-10T14:36:59.250995+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 6880／損益 3880／PFS 229.3%
- 参照：{"final_receipt_sha256": "02a53462a9c0b311097796d89bca672611bb56daccbde7f85f95962ab6097b55", "result_receipt_sha256": "4ea4f115176ca678a068f46ba62694bded8b8934fecf21fd97e24b063c4559c8", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e925f691f72bd71d2e596bace1abca5596ec17d86b5a33ea998332486cc1db12", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 6880, "pfs": 47.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T05:37:43.992475+00:00", "source_receipt_sha256": "c2d0bed6788face964ea3f87f43d02b9d22f5efb9a16a2bb6afe6842dbf57beb", "signed_final_at": "2026-12-10T05:37:56.053818+00:00", "delivered_ticket_sha256": "32bdca47d3aa59376505f5e80f221667096d296b1c0fba38e431adb26ed4c0d5", "settled_ticket_sha256": "02a53462a9c0b311097796d89bca672611bb56daccbde7f85f95962ab6097b55"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 7, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 229.3, "profit_loss": 3880, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `90d5e325293e5d36`／Learning State `f92944e6a924`</sub>
