# 2026-12-04 SON_07 詳細反省（自動・実購入なし）

- 公式着順：6-3-8-9-4（上位3頭 [6, 3, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_07.r2", "ticket_sha256": "e074e112ea00dc72688f46830f9f1bca77771a06b5d09c91b9b10f8d48731bd9", "frozen_at": "2026-12-04T12:55:15.117571+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 4070／損益 -1930／PFS 67.8%
- 参照：{"final_receipt_sha256": "65b959b494abd25d64d7dd813af2b8b62bb01abe384b9e470befc7d52b21202f", "result_receipt_sha256": "69463f07ebd1ffaeb3b5c9a155d71cb4ff7f06f6c8141d47477fc074a7ec108e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "77649872e80a53e484a76f04557c2c3a49d2e812719f9c5b6236147ce3ec93d7", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 30090, "pfs": 250.8}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T04:30:10.093359+00:00", "source_receipt_sha256": "3fd6fba64598a431b69923f6ab8b740e6706fe56451b2b89aa6cb7351fbc0880", "signed_final_at": "2026-12-04T04:30:21.152860+00:00", "delivered_ticket_sha256": "c541c34534d5b96aef71b6e6b284c92b3fc8a5d6ec54e79543bba1ad335a6807", "settled_ticket_sha256": "65b959b494abd25d64d7dd813af2b8b62bb01abe384b9e470befc7d52b21202f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 3, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 67.8, "profit_loss": -1930, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 67.8, "tickets": 60, "payout": 4070} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `aaa2373365b71d07`／Learning State `34c410d76a66`</sub>
