# 2027-01-02 SON_10 詳細反省（自動・実購入なし）

- 公式着順：8-10-11-5-7（上位3頭 [8, 10, 11]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 11／2着 2／3着 3；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_10.r2", "ticket_sha256": "79161e3626b59313b1ef2c320bcf95f8fc4be49fc0dd017a3c80d0b80b97eb84", "frozen_at": "2027-01-02T14:57:24.489222+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1360／損益 -4640／PFS 22.7%
- 参照：{"final_receipt_sha256": "73575bf9001908a1d749eaac91528204bd236a85525d90ed7223b992fef086a3", "result_receipt_sha256": "c31021ae3240426e049b61890688c8ece2e91f572a78d0babf5386a4b40046e6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "26b57fd3d3f6ac7f1676dabe31e4ab3c62548ef3d421bd01e3132a8bb90ededa", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 5640, "pfs": 39.2}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T06:07:09.487891+00:00", "source_receipt_sha256": "fc25d59a8000840a49bfb068e271c629a726cf7fd6a2d25cf495501ea78de308", "signed_final_at": "2027-01-02T06:07:24.137241+00:00", "delivered_ticket_sha256": "1a5a411b285f9ed819fbb622ebb8a06e91064e4ae83d3d80bd2ef5e306de593b", "settled_ticket_sha256": "73575bf9001908a1d749eaac91528204bd236a85525d90ed7223b992fef086a3", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [12]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 10, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 22.7, "profit_loss": -4640, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 22.7, "tickets": 60, "payout": 1360} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0cc3809866fb0bd7`／Learning State `76daba3d1d2a`</sub>
