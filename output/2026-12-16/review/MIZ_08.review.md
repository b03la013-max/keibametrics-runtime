# 2026-12-16 MIZ_08 詳細反省（自動・実購入なし）

- 公式着順：3-10-2-8-6（上位3頭 [3, 10, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 700／損益 0／PFS 100.0%
- 参照：{"revision": "MIZ_08.r2", "ticket_sha256": "c3fd3189951962f366ebf54db0cf27ba184d8a137de447f09ee6afa755696c4b", "frozen_at": "2026-12-16T13:53:22.550552+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 10；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 910／損益 -2090／PFS 30.3%
- 参照：{"final_receipt_sha256": "bc5679565e6ed092caf265c073faf6dd40f4388328f33d2950688d95f9f950bd", "result_receipt_sha256": "af948f39295490e992bff8f67869a92b601212582429196041f467ef401b98b9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "751ff7b982c0b5264f6d2514e644929cd302b65d9b4140f26457fe117ced5c00", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1480, "pfs": 11.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T04:55:35.133821+00:00", "source_receipt_sha256": "73c63533acd4a3ace7beb26a35ca1e310a169b14354f05ce427879211a4401f8", "signed_final_at": "2026-12-16T04:55:44.403441+00:00", "delivered_ticket_sha256": "cf104de5052659e377d50d2cf0d6b21d9013cece114b4f46e0f6716e030d54b1", "settled_ticket_sha256": "bc5679565e6ed092caf265c073faf6dd40f4388328f33d2950688d95f9f950bd"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（チャルドーニ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 10, 2], "rescues": ["PAIR_THIRD_RESCUE"], "supports": ["WINNER_ROLE_C |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 30.3, "profit_loss": -2090, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 30.3, "tickets": 30, "payout": 910} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cf149a58c73b6360`／Learning State `8d1109a4836f`</sub>
