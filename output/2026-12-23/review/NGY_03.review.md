# 2026-12-23 NGY_03 詳細反省（自動・実購入なし）

- 公式着順：2-6-11-9-4（上位3頭 [2, 6, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_03.r2", "ticket_sha256": "8bb136e725ce0a23a9a2ad62ca7cd859bcc7975d10f264195727545c0cad3766", "frozen_at": "2026-12-23T15:17:16.598514+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1150／損益 -1850／PFS 38.3%
- 参照：{"final_receipt_sha256": "07fcfa68963ca8c3a616e7a486ef1666937e9b9212c0de1337b5b15b7d69ffb9", "result_receipt_sha256": "3a5bd4822cb294f77a2d9594dba31e72c26e607aff56645dd04ec2245d906ba9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "298e1260493af262cf5c2f0c756aabd2f579d923a0b625f52d207bf038880c48", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 4040, "pfs": 28.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T06:19:20.717027+00:00", "source_receipt_sha256": "5a0509f2d1d7347ae967a87474260c024494314e7a7e0e8431ec5d50113f6f19", "signed_final_at": "2026-12-23T06:19:30.049902+00:00", "delivered_ticket_sha256": "736f262c0d01b3f207aae99a4b7b4f3a74ba8f899ffedbddeaa7460f91e52544", "settled_ticket_sha256": "07fcfa68963ca8c3a616e7a486ef1666937e9b9212c0de1337b5b15b7d69ffb9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 6, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 38.3, "profit_loss": -1850, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 38.3, "tickets": 30, "payout": 1150} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `86bc45477fdb45e8`／Learning State `a0197f6e8c3e`</sub>
