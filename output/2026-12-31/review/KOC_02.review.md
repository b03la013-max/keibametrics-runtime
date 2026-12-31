# 2026-12-31 KOC_02 詳細反省（自動・実購入なし）

- 公式着順：2-7-6-3-4（上位3頭 [2, 7, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 140／損益 -560／PFS 20.0%
- 参照：{"revision": "KOC_02.r2", "ticket_sha256": "25f8d5d45f62c81d29ea00f283dd38a73875b4814568969222ef34388f41bafb", "frozen_at": "2026-12-31T13:41:28.983579+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4450／損益 -1550／PFS 74.2%
- 参照：{"final_receipt_sha256": "020a51925771cd93ff93cce712aa725b70ec95d144001aae949a120f43289495", "result_receipt_sha256": "dcebedd9b500e400a562b30e1be3285497780a2d65ee0f596172980086cefc5b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "baa380b7a26200bfd39197324dd0fb8b387a117b05d00ac2d6a623579a5c2009", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 4450, "pfs": 37.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T04:49:36.483315+00:00", "source_receipt_sha256": "5816bace2a5a0d5cf20ff031251bf94621b871db041eeb43612902989e778ce8", "signed_final_at": "2026-12-31T04:49:44.160153+00:00", "delivered_ticket_sha256": "e1d3996785f15b14b98866dcc87464ced2dd1c868a5d2c4a384fd019522c5e9b", "settled_ticket_sha256": "020a51925771cd93ff93cce712aa725b70ec95d144001aae949a120f43289495", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ベアエクスプレス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 7, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 74.2, "profit_loss": -1550, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 74.2, "tickets": 60, "payout": 4450} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0ea3ebf016085a20`／Learning State `921b27e1580b`</sub>
