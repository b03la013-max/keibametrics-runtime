# 2026-12-07 NGY_12 詳細反省（自動・実購入なし）

- 公式着順：9-1-7-2-6（上位3頭 [9, 1, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 8／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_12.r2", "ticket_sha256": "e6ddcd262c77587cd9dafeb204acef74a77ef8987efa763864df39ab89a51d2b", "frozen_at": "2026-12-07T19:45:50.316460+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 22050／損益 16050／PFS 367.5%
- 参照：{"final_receipt_sha256": "dcee94405f39c6e3eb1d7934d179bddd3cf90ade88f93f37da5b190a852e175a", "result_receipt_sha256": "236d6f8d4d3c4e796d1ce25473d33d00c5eb8df44682f0a8bdf16b12a8dd16a7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3d3e4a3a06132a4a0b317b2f7b8650846d152fe77b199cec6a2b6cc30e1a641d", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 102010, "pfs": 653.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T10:48:52.189602+00:00", "source_receipt_sha256": "fcef06f9d14022a208df6e2ceceac748b1fcdec8d9532646f96cee0f36480ad4", "signed_final_at": "2026-12-07T10:49:06.693503+00:00", "delivered_ticket_sha256": "3ea0694c5e4459c889cb5413945ad4ec9acd7037b4970a3c478437c07b764d4f", "settled_ticket_sha256": "dcee94405f39c6e3eb1d7934d179bddd3cf90ade88f93f37da5b190a852e175a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 5, "SRI-L": 3, "T3I-L": 6, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 1, 7], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | OK | {"pfs": 367.5, "profit_loss": 16050, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1991345555b03ac1`／Learning State `552617d11ffb`</sub>
