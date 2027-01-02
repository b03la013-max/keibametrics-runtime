# 2027-01-02 SON_11 詳細反省（自動・実購入なし）

- 公式着順：6-3-2-4-1（上位3頭 [6, 3, 2]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1540／損益 840／PFS 220.0%
- 参照：{"revision": "SON_11.r2", "ticket_sha256": "3264c3ce15c88540f07cb99dc716a7c4ff46e3ace8b8e6e5daef59c7e712b8d3", "frozen_at": "2027-01-02T15:31:41.629737+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 3580／損益 -2420／PFS 59.7%
- 参照：{"final_receipt_sha256": "757aff487028efad25e8d1a6394f285466d014a504b81dbe3e5cb96304441640", "result_receipt_sha256": "0883cf095bdf4bbbb33520edc08e2c76b938be95b10762e2cabc8a5408e5bcc1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1f9bea595ea1ae3af90c60491638dc55c65ee873c217ab974ada4462f9da24df", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 11740, "pfs": 111.8}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T06:40:12.804704+00:00", "source_receipt_sha256": "3e87b14eb7e48d645de7d5917022361d6e60687c9986eb31b25c05c7d94378f6", "signed_final_at": "2027-01-02T06:40:25.449679+00:00", "delivered_ticket_sha256": "0956abc917e3db3554d0d7a5112eb71c77cba97bcd24aa4379436346e986f814", "settled_ticket_sha256": "757aff487028efad25e8d1a6394f285466d014a504b81dbe3e5cb96304441640", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 3, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 59.7, "profit_loss": -2420, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 59.7, "tickets": 60, "payout": 3580} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e709e0cbd35fbdac`／Learning State `164d5aea7723`</sub>
