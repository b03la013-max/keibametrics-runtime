# 2026-11-30 KNZ_05 詳細反省（自動・実購入なし）

- 公式着順：4-6-3-2-5（上位3頭 [4, 6, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 1600／返還 0／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"revision": "KNZ_05.r2", "ticket_sha256": "42c086de670717a4394ad076e5d58a5fcb6b6715c792485b79fc3ef994d98af1", "frozen_at": "2026-11-30T14:20:15.156082+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1400／損益 -4600／PFS 23.3%
- 参照：{"final_receipt_sha256": "68c9359303cba13ea26f5970bdad276cacee1bf2d024ff7ff8748c1e49d5e97f", "result_receipt_sha256": "8ea79bc19674a677ae0c46d0be1c875e2cc61c20a58a1e01572a4812bb3e51f1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b07052f8da28e200add4e97ba20814e6ad4e04d6550b4281ff5a4204c8d56cf1", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1400, "pfs": 15.6}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T05:57:14.057333+00:00", "source_receipt_sha256": "3baf3e67b1b0718132e5dc646f055d793d711f3a7658aa9e162190deaca73485", "signed_final_at": "2026-11-30T05:57:23.439516+00:00", "delivered_ticket_sha256": "8793375a23f65b2d1beff36f3d146b77a0cc847cfefea35799d4526ab5f062bb", "settled_ticket_sha256": "68c9359303cba13ea26f5970bdad276cacee1bf2d024ff7ff8748c1e49d5e97f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 6, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 23.3, "profit_loss": -4600, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.3, "tickets": 60, "payout": 1400} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `86716c5d3dc46801`／Learning State `c34a2d27d24c`</sub>
