# 2026-12-10 SON_12 詳細反省（自動・実購入なし）

- 公式着順：11-8-2-1-10（上位3頭 [11, 8, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 7；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1970／損益 1270／PFS 281.4%
- 参照：{"revision": "SON_12.r2", "ticket_sha256": "78d8d062dc50cf6a171d526af31c234f7c871ceb1c2cd08d8aa71506448838cf", "frozen_at": "2026-12-10T15:56:30.165101+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1070／損益 -1930／PFS 35.7%
- 参照：{"final_receipt_sha256": "e4e02c3fbda956952f8d64393914232ec011cf144bab40484ae1657bcd9eeb7a", "result_receipt_sha256": "9daf4590f22592f1f636113553d8044ae2bdd548bf9c9255daffa9df2a267d5b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d3d5a7c71a0855870b688d272aa4b3531150e6f9d8177b386d09ace8a6adca6e", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 9340, "pfs": 64.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T06:57:25.667728+00:00", "source_receipt_sha256": "298e7c257948b639a431da71569495c8289ec3f3a68782cb4e2bc9be4b7695ef", "signed_final_at": "2026-12-10T06:57:38.267880+00:00", "delivered_ticket_sha256": "8e02f0e8c7fd2efa7bcfd78b68c492da9633cb6c7ade0738d86166e40f9fba8b", "settled_ticket_sha256": "e4e02c3fbda956952f8d64393914232ec011cf144bab40484ae1657bcd9eeb7a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [11, 8, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 35.7, "profit_loss": -1930, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 35.7, "tickets": 30, "payout": 1070} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e43904db32dbef54`／Learning State `ce7cfee614e7`</sub>
