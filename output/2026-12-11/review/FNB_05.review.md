# 2026-12-11 FNB_05 詳細反省（自動・実購入なし）

- 公式着順：5-6-2-3-9（上位3頭 [5, 6, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 10；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 130／損益 -570／PFS 18.6%
- 参照：{"revision": "FNB_05.r2", "ticket_sha256": "cc05593f0e4b207d5fd68ada2a6d8684db05e77be85a5c21a190657639dc9e0e", "frozen_at": "2026-12-11T16:06:54.136759+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 10；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1900／損益 -1100／PFS 63.3%
- 参照：{"final_receipt_sha256": "bc4c6d485a0924c33678e452051cf1a9cc0c09da6e3a9374e468fc01da75bab9", "result_receipt_sha256": "c41e965081d1c4d095f26199a15b97f7c51a2f9dc877ad972e94d5f834df252f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1747585a73f9d45ee3858e74e39283ad9c7c60ead9de6a3defa4522674e06d8f", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 4290, "pfs": 32.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T07:09:00.947604+00:00", "source_receipt_sha256": "56f54af0b7559a872d9a3c0c63996b70821b9a95c17ffaa1941f89e22d87f716", "signed_final_at": "2026-12-11T07:09:13.192618+00:00", "delivered_ticket_sha256": "8f30d90fa03a3db57fc2a3cecf1e52bcfc4dd9a55f2ee55fd4483046d1d6c9c7", "settled_ticket_sha256": "bc4c6d485a0924c33678e452051cf1a9cc0c09da6e3a9374e468fc01da75bab9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 6, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 63.3, "profit_loss": -1100, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 63.3, "tickets": 30, "payout": 1900} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `75e16bcb0c6025c1`／Learning State `be73badba766`</sub>
