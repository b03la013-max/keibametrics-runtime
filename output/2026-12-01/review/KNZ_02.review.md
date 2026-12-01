# 2026-12-01 KNZ_02 詳細反省（自動・実購入なし）

- 公式着順：9-4-8-7-1（上位3頭 [9, 4, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 9；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 1600／返還 0／払戻 240／損益 -1360／PFS 15.0%
- 参照：{"revision": "KNZ_02.r2", "ticket_sha256": "1cf31ad110147a8d0c844c2afe02e1accb7caebb8582d7321a4ec04a021ee754", "frozen_at": "2026-12-01T14:00:19.108564+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 9；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 240／損益 -5760／PFS 4.0%
- 参照：{"final_receipt_sha256": "4bb31da2e13de5e41bdc015119a65dc107cb8e9b6fff995b057d3e53019fb82c", "result_receipt_sha256": "74d68a7ff91f3e3881777bbe8fb54b8c6149a719c34eb0425a38465576cb14d0", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d367faa6f6316fbbb9ba679a5f4333eac9059ab7652fec99354b98bc44c2d4bb", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 1140, "pfs": 9.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-01T05:04:47.674114+00:00", "source_receipt_sha256": "e098f950fed7281011185419b38071ecb0de734358127bf8beffc124c821bfa3", "signed_final_at": "2026-12-01T05:04:58.326037+00:00", "delivered_ticket_sha256": "08c7fa4dd42ed40981faf11b436af11b030e2dc296d4c2cb8cd01d3b77ffb8c7", "settled_ticket_sha256": "4bb31da2e13de5e41bdc015119a65dc107cb8e9b6fff995b057d3e53019fb82c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 7, "HPI-L": 2}, "ruled_neutral_share": 0.077} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 4, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 4.0, "profit_loss": -5760, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 4.0, "tickets": 60, "payout": 240} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `60d44918a1ce2f07`／Learning State `e0d8e9585537`</sub>
