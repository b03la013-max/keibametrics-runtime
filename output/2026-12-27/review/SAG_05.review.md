# 2026-12-27 SAG_05 詳細反省（自動・実購入なし）

- 公式着順：7-3-12-1-10（上位3頭 [7, 3, 12]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 4／3着 10；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 1600／返還 0／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"revision": "SAG_05.r2", "ticket_sha256": "c90144bfc572ddf2d3726fd4748475ed556d2c8a41aa01c504a2130c9b79ba33", "frozen_at": "2026-12-27T16:57:25.764638+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 5620／損益 -380／PFS 93.7%
- 参照：{"final_receipt_sha256": "69bb2296b85fadc561e106c23e7181d7eea424c5a925b0db4f85a0bdc9ded2fa", "result_receipt_sha256": "d08b83a20861a2d3e4ea1c486b8ddf1d3dffd23514577e8197e52104f978751c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b4a4ad1dd42ba4ac44ac6bcfadb35c1e67e8c5b5c4f181fa6ab1074b62dad6e5", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 45430, "pfs": 291.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-27T07:59:25.997704+00:00", "source_receipt_sha256": "271f18c23033a7a6c45cb10761990a365ec74f557eec83b91064e5d26c8808d5", "signed_final_at": "2026-12-27T07:59:41.530976+00:00", "delivered_ticket_sha256": "afb40801294c94546bdb9e2b8454bba763eb1dc2786bb17ac8b1cd057c905f9c", "settled_ticket_sha256": "69bb2296b85fadc561e106c23e7181d7eea424c5a925b0db4f85a0bdc9ded2fa", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 3, 12], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 93.7, "profit_loss": -380, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 93.7, "tickets": 60, "payout": 5620} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5a6ad6e9984e71c8`／Learning State `d910393a9cb3`</sub>
