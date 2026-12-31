# 2026-12-31 SON_02 詳細反省（自動・実購入なし）

- 公式着順：8-1-2-4-6（上位3頭 [8, 1, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 430／損益 -270／PFS 61.4%
- 参照：{"revision": "SON_02.r2", "ticket_sha256": "883ed70b9537e598cbeebe5ebe14e57855655c8cb3dcdd1067830d8d11fd4e06", "frozen_at": "2026-12-31T10:32:20.068782+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 150／損益 -5850／PFS 2.5%
- 参照：{"final_receipt_sha256": "77c9615295b28fd069b8567fb63e673b14ba4e4a46f08c78644d73a55b682d36", "result_receipt_sha256": "9362baa281bcc762315a6859edb11363360b5c87bbe4d7ebb080f949d7950077", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "21281f101464b3ffaccf2b3bb27c178f1da01153112a1080627c58af81385a17", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 590, "pfs": 6.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T01:33:22.497684+00:00", "source_receipt_sha256": "e73880688274ea4a42586cffc8d1ae07426bce3690b9efd7357e0363722d5a8b", "signed_final_at": "2026-12-31T01:33:29.272769+00:00", "delivered_ticket_sha256": "fa5269779b5feba21e1eaedcf0180dbc860658c025fee05d394bd7e9ef7d87d5", "settled_ticket_sha256": "77c9615295b28fd069b8567fb63e673b14ba4e4a46f08c78644d73a55b682d36", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [7]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（オクトンハッチ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 1, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 2.5, "profit_loss": -5850, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 2.5, "tickets": 60, "payout": 150} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d62ef2ebd94061cb`／Learning State `4cce2ae39e8d`</sub>
