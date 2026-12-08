# 2026-12-08 KNZ_01 詳細反省（自動・実購入なし）

- 公式着順：3-2-4-6-7（上位3頭 [3, 2, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 False；Pair条件付き3着 True
- 投資 800／返還 0／払戻 520／損益 -280／PFS 65.0%
- 参照：{"revision": "KNZ_01.r2", "ticket_sha256": "8fc5e88298a2ce387a552c5ad57c6ebd2d3fcf243b4ecd40aef7204b0e6305e8", "frozen_at": "2026-12-08T13:45:17.649217+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1140／損益 -4860／PFS 19.0%
- 参照：{"final_receipt_sha256": "902e8289b29be91bbb9abe9036302134e49530426d4a54a49ffb91e3c602cc23", "result_receipt_sha256": "d5d39a035b66387cc02ed81aea2cba43667488c77d926bf73ce690f9cf3b5315", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c3a6b64e135537bafa8c4d15ea2bb2b875657f01bc9afa2883d3751ecc2bf968", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1140, "pfs": 12.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T04:48:25.183945+00:00", "source_receipt_sha256": "2b07748f2d01ca7a8edf4ff191785dfebc1b5b924ea564d81b13981f1023fe26", "signed_final_at": "2026-12-08T04:48:38.659632+00:00", "delivered_ticket_sha256": "c4136801c665ea1637f29cf7b51d7d0c805d57ecdb69b0c035b2d33c59f46253", "settled_ticket_sha256": "902e8289b29be91bbb9abe9036302134e49530426d4a54a49ffb91e3c602cc23"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.074} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 19.0, "profit_loss": -4860, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 19.0, "tickets": 60, "payout": 1140} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7bab11f2eecda4b1`／Learning State `4760c59c7f74`</sub>
