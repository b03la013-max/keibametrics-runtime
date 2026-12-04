# 2026-12-04 KSM_05 詳細反省（自動・実購入なし）

- 公式着順：4-11-7-8-10（上位3頭 [4, 11, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 7／3着 5；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_05.r2", "ticket_sha256": "f2b8a4d277f7055e9e72d5557c2268ded61864b8eb9534076cb1afc7867335bc", "frozen_at": "2026-12-04T11:45:12.634311+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 6／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 14040／損益 8040／PFS 234.0%
- 参照：{"final_receipt_sha256": "77efbc4c7d666b18f3f451b5c919fc42cae4a29250a9f9012f1f768eaca93733", "result_receipt_sha256": "aa9ad972bef0f28295acfcadad9681b61c3ba99cd55237545e5999c704cd6866", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f193e1083d2539f92fa74293e65259acb6ec032d567c97935b446b227899e3e5", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 136980, "pfs": 951.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T03:20:02.732258+00:00", "source_receipt_sha256": "cd90d827512f6744ca5aaeed5c75621bd482784c46202f57d16b25ea1b2246ff", "signed_final_at": "2026-12-04T03:20:14.792719+00:00", "delivered_ticket_sha256": "1ff86b0fde84f7522714240bdfd44f8d61d1da96f42885e73c9b5d38bbd2fadc", "settled_ticket_sha256": "77efbc4c7d666b18f3f451b5c919fc42cae4a29250a9f9012f1f768eaca93733"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 3, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 6, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 11, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | OK | {"pfs": 234.0, "profit_loss": 8040, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cdedf5d0e4376cd5`／Learning State `4f7a7e14f118`</sub>
