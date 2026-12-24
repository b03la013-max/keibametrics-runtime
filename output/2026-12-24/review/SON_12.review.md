# 2026-12-24 SON_12 詳細反省（自動・実購入なし）

- 公式着順：1-4-3-7-9（上位3頭 [1, 4, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 730／損益 30／PFS 104.3%
- 参照：{"revision": "SON_12.r2", "ticket_sha256": "35a7f47fee37bd45eb7971ffa1c35314292e3ca101f19e10afb7bdfd9431af99", "frozen_at": "2026-12-24T16:07:33.649398+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1490／損益 -1510／PFS 49.7%
- 参照：{"final_receipt_sha256": "6628289732222c58eb9fd658e4e8e5c62a5084a78cf79a825fbbb4c27fd139e1", "result_receipt_sha256": "4b1bd87126ec154f3ebb42331fe2de7259b34662003cac9c8097ed9c2ce10106", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "62e8d93239186bec1ae94e2cfce052e73152248be081121a8e25e582561bde1e", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 1490, "pfs": 9.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T07:09:33.103653+00:00", "source_receipt_sha256": "904d50d78cce2698b613a5010d0d0673f7c99fdd98b954c2cccadb0b2137678a", "signed_final_at": "2026-12-24T07:09:46.898504+00:00", "delivered_ticket_sha256": "76738b73e003366d9bd8ec1dc64f7dcd6f2c7fcff663618f961ddb002fcf0321", "settled_ticket_sha256": "6628289732222c58eb9fd658e4e8e5c62a5084a78cf79a825fbbb4c27fd139e1", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 4, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 49.7, "profit_loss": -1510, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 49.7, "tickets": 30, "payout": 1490} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d6527e31c1fc1f60`／Learning State `86da02edd305`</sub>
