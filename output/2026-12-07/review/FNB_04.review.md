# 2026-12-07 FNB_04 詳細反省（自動・実購入なし）

- 公式着順：8-4-3-10-6（上位3頭 [8, 4, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1110／損益 410／PFS 158.6%
- 参照：{"revision": "FNB_04.r2", "ticket_sha256": "adeec7faaba31ed149616042ff2ba649b9404fcbb8eb261adfa1767fb3b814b7", "frozen_at": "2026-12-07T15:36:17.042135+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 8／3着 2；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "2569cb3b5ae0496dad474b7d7db44c844c95d44129fb1044d5971a761a74cfcf", "result_receipt_sha256": "27333e57513f5cd3fd6045ff06ef8ee1cd3ebd3fb75beb8fc0c504a54b65149d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "dd728c122b86ce482e890dae6c038ccc27f8d1de345fa5fb03a9d49461e2f009", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T06:39:37.523077+00:00", "source_receipt_sha256": "db0eb649a20de8746a05b256ea7e544ae35586203fe931ec7ea237841b64d13d", "signed_final_at": "2026-12-07T06:39:50.287958+00:00", "delivered_ticket_sha256": "77adcd9e6145c9aa293a35f7b24a4e949bf01a4e406713c3bcdc5ca8e2a7b80d", "settled_ticket_sha256": "2569cb3b5ae0496dad474b7d7db44c844c95d44129fb1044d5971a761a74cfcf"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 5, "T3I-L": 8, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 8, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 4, 3], "rescues": ["WINNER_ROLE_RESCUE", "P2_ROLE_RESCUE", "ORDERED_P |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": ["PAPER ◎ was the winner"]} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f0dfc1f8ce1ff4e2`／Learning State `017131395505`</sub>
