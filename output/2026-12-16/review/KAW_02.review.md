# 2026-12-16 KAW_02 詳細反省（自動・実購入なし）

- 公式着順：11-5-4-7-1（上位3頭 [11, 5, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 8；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 120／損益 -680／PFS 15.0%
- 参照：{"revision": "KAW_02.r2", "ticket_sha256": "4477284ef1164271fec32169f828fa4ecccd75a2f8399ef77f402c11af8160a6", "frozen_at": "2026-12-16T14:38:26.716037+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 12；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 440／損益 -2560／PFS 14.7%
- 参照：{"final_receipt_sha256": "e870fb2a54ecff3134819a82d8f61920dd0256b2d7cd2c21c1ea13ac2a27c44e", "result_receipt_sha256": "d8fb2cd252a25205f933a750895b3ce61f8dfb41b0f4f9e2525c4bc7cfbe8b5c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ccb21b922dde1930406fe4f8031e42e9f4146462893729c969b8b72632a0233c", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 2860, "pfs": 18.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T05:41:10.710866+00:00", "source_receipt_sha256": "2340d09ef98b5debf5822be5cf92e2466749c543f6f00d1628ac845afe277c28", "signed_final_at": "2026-12-16T05:41:21.895062+00:00", "delivered_ticket_sha256": "814ec926d20b54f10347855bc58f82070e1c88a75375a6d07d0dc5bdb5ed4e13", "settled_ticket_sha256": "e870fb2a54ecff3134819a82d8f61920dd0256b2d7cd2c21c1ea13ac2a27c44e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 12, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 5, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "ORDERED |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 14.7, "profit_loss": -2560, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 14.7, "tickets": 30, "payout": 440} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `48eea2567f16f784`／Learning State `4dfe48f960e9`</sub>
