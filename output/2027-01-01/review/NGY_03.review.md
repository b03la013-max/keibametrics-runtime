# 2027-01-01 NGY_03 詳細反省（自動・実購入なし）

- 公式着順：10-8-11-9-12（上位3頭 [10, 8, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 9；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 400／損益 -300／PFS 57.1%
- 参照：{"revision": "NGY_03.r2", "ticket_sha256": "04c36e18b573cb8bd4c185576c359a4f6512460a061f9bb23ee13c2400303dd2", "frozen_at": "2027-01-01T12:47:19.381718+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 9；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1580／損益 -4420／PFS 26.3%
- 参照：{"final_receipt_sha256": "c44b0c9d7b0e0aa31b73a6e58f609504fe2a0eda2792adb42b942dec250163dc", "result_receipt_sha256": "591ef8c316d238ebe87bcb8d8e8f1902e04b0d4ed651f30e941075f0fa6e1e52", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0dda649a13f5e9e49b74c01d63e427266a8f1b816dbd3eacda9f27aefb7d6a47", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 18370, "pfs": 117.8}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T03:48:21.887911+00:00", "source_receipt_sha256": "2283960d9de79cda1e5a4e972c5d0059b1eebc395a534a346115f3f959a2bf55", "signed_final_at": "2027-01-01T03:48:31.118711+00:00", "delivered_ticket_sha256": "888fece3bfa3d0aa3a11879cccc025a110a989644434b44264ba92d8ba4fb252", "settled_ticket_sha256": "c44b0c9d7b0e0aa31b73a6e58f609504fe2a0eda2792adb42b942dec250163dc", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 8, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 26.3, "profit_loss": -4420, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 26.3, "tickets": 60, "payout": 1580} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a88b3ab6b7751349`／Learning State `32c97d301026`</sub>
