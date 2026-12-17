# 2026-12-17 KAW_02 詳細反省（自動・実購入なし）

- 公式着順：6-3-4-2-1（上位3頭 [6, 3, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 2160／損益 1360／PFS 270.0%
- 参照：{"revision": "KAW_02.r2", "ticket_sha256": "ac7bbe72a9cfaea8e8ca6ad1e8bb8e3d49a89698bd9443af1ce09d509b468e9b", "frozen_at": "2026-12-17T14:37:38.391031+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 3900／損益 900／PFS 130.0%
- 参照：{"final_receipt_sha256": "1eac840fe062fbde5557fe421947e87ad9e9d8639e4f2d5dfaa6b1bed725d9d9", "result_receipt_sha256": "0c122f0df78c32dab73de0e300816b4c5809daa385dd01a07c6f7d9a80a2944e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "904342883ed495b441eb3efad2a80c99da2b95b6aaa89e4f0acfa276be42df8b", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 3900, "pfs": 43.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T06:07:09.931242+00:00", "source_receipt_sha256": "b0d302b0ebaa1bd4bd76dd0de8f8866f016034c14a95fd613d3eb94c3220177b", "signed_final_at": "2026-12-17T06:07:21.045115+00:00", "delivered_ticket_sha256": "bf8163609b51359ba49ac3ac962843857db6ae858287d0a6a89fa0fc708af2ef", "settled_ticket_sha256": "1eac840fe062fbde5557fe421947e87ad9e9d8639e4f2d5dfaa6b1bed725d9d9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 3, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 130.0, "profit_loss": 900, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `63483fe4046a157c`／Learning State `346f009b5066`</sub>
