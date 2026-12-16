# 2026-12-16 SON_06 詳細反省（自動・実購入なし）

- 公式着順：9-10-1-8-6（上位3頭 [9, 10, 1]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 6／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 210／損益 -490／PFS 30.0%
- 参照：{"revision": "SON_06.r2", "ticket_sha256": "5db070e1cc75f27920fb53d9fbce43b959552a57fa187592f96377e21ce7138b", "frozen_at": "2026-12-16T12:32:24.371049+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 8220／損益 5220／PFS 274.0%
- 参照：{"final_receipt_sha256": "06ba3e6ed462e363d54e45cf94cf657c5ff4c5452b263b913ea978a8ae9e5b65", "result_receipt_sha256": "d0b4e01216c68141da4deb80ea8e44c780de2453536e25abb310619dd108fdea", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "706ad4cebd906c854dad5304dc81c98716bad1b7e07607aa3de1af375e3b6a6f", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 8220, "pfs": 57.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T03:34:32.678722+00:00", "source_receipt_sha256": "3a1c656cc41ae77342e68a98b4b68ada8a34f36d5f229fe6738cf6dbd91d30de", "signed_final_at": "2026-12-16T03:34:47.096537+00:00", "delivered_ticket_sha256": "ca948e4dbf8fb88a25d24224632f883f8d54a2772f8e170e5bc019930ae07a91", "settled_ticket_sha256": "06ba3e6ed462e363d54e45cf94cf657c5ff4c5452b263b913ea978a8ae9e5b65"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 10, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 274.0, "profit_loss": 5220, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `79d0861e5b8b84a0`／Learning State `24599226a9b3`</sub>
