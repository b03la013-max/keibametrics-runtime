# 2026-12-10 SON_08 詳細反省（自動・実購入なし）

- 公式着順：9-5-4-2-3（上位3頭 [9, 5, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 5／2着 1／3着 8；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 1600／損益 900／PFS 228.6%
- 参照：{"revision": "SON_08.r2", "ticket_sha256": "7cacf5d9bf7342a05c1f9f8ffface3c607482035164ff219d4f91b634bcb2a9e", "frozen_at": "2026-12-10T13:36:23.378546+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 9770／損益 6770／PFS 325.7%
- 参照：{"final_receipt_sha256": "18778b7f9794baa40511a11d2370f01e172e45e1bc4054cba6f6ab3b4baed1f5", "result_receipt_sha256": "29133f68efc789ad13f4f630191d09a06c09ffd412aaf49af9a5d1240f9ec6c0", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b3213ca98160115b122acde6d452b441014f61e60bb9be77d351097be971d968", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 285530, "pfs": 2379.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T04:38:38.731234+00:00", "source_receipt_sha256": "d22300942bb1b04dcf04f2c1b341cf2f458dd893f6f39a5922e7be44c42ebfe2", "signed_final_at": "2026-12-10T04:38:50.422001+00:00", "delivered_ticket_sha256": "34dc26a99f46c5c9a1c760c49c57c2954632696f14a7807deb64821ad33681eb", "settled_ticket_sha256": "18778b7f9794baa40511a11d2370f01e172e45e1bc4054cba6f6ab3b4baed1f5"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 5, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 325.7, "profit_loss": 6770, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bdc9dd01dfb541e5`／Learning State `4adcd1ff0d17`</sub>
