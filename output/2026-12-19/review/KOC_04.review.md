# 2026-12-19 KOC_04 詳細反省（自動・実購入なし）

- 公式着順：3-1-6-9-5（上位3頭 [3, 1, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 11；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_04.r2", "ticket_sha256": "110cba218a1efae2ec5b626479ecace86efd0a169b05394c0474bb1035b29ed8", "frozen_at": "2026-12-19T15:57:27.805392+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 10；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2700／損益 -3300／PFS 45.0%
- 参照：{"final_receipt_sha256": "bfa72a66c1e0b683fe04058ecc6fb4d755abee76f406a5a5edf62b8349542fab", "result_receipt_sha256": "010adf06804a43a32b91c4616dfe61fb34cb52ed3d6221fea82c26eef7410907", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5d0c6e8a3b83ec47dad66fb9649b9543c26ae913c9c44f08ce29e1b00333678d", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 28100, "pfs": 195.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-19T07:25:07.237465+00:00", "source_receipt_sha256": "f752c3f2192e4f3dab7264dec6709196e7a315347acd89968fb672f8af453601", "signed_final_at": "2026-12-19T07:25:20.833632+00:00", "delivered_ticket_sha256": "f73feb5996603da54c7f9023f4c1d1ab3be1488db803d47958f15bb7f026b3be", "settled_ticket_sha256": "bfa72a66c1e0b683fe04058ecc6fb4d755abee76f406a5a5edf62b8349542fab"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（コノヨルヲトメテヨ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 1, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 45.0, "profit_loss": -3300, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 45.0, "tickets": 60, "payout": 2700} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3aff79c697ba0d93`／Learning State `6eaf375e4749`</sub>
