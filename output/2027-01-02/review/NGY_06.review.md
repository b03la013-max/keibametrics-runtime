# 2027-01-02 NGY_06 詳細反省（自動・実購入なし）

- 公式着順：7-9-3-8-5（上位3頭 [7, 9, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 5／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 970／損益 270／PFS 138.6%
- 参照：{"revision": "NGY_06.r2", "ticket_sha256": "c8e55cc6dde337869d519a9caa308582d1814dfad7665c39f41e30fa64c15c9e", "frozen_at": "2027-01-02T14:37:03.896360+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2600／損益 -3400／PFS 43.3%
- 参照：{"final_receipt_sha256": "b21f97e1eb9b918bf9a12cabbfc1c9af94adc00d3bebf49fb1f0971297dbdda1", "result_receipt_sha256": "119d46905d858be393a79b6958c0985ffb943d9d2d8c5191987682b3bbb97228", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "61e62c4ba5843092ee82357c772f7e23d52ccc120c0bf3a80fc54b6c93a830b9", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2600, "pfs": 18.1}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T05:43:07.980089+00:00", "source_receipt_sha256": "c0c8f893f09cc88db1a3994180419e9010cf039b4dba1af4a9ea27f86e417fd2", "signed_final_at": "2027-01-02T05:43:18.794746+00:00", "delivered_ticket_sha256": "d66e3d9698d19ae238832da07c20d22373d6aefe962a5e641af0fbd514955f5f", "settled_ticket_sha256": "b21f97e1eb9b918bf9a12cabbfc1c9af94adc00d3bebf49fb1f0971297dbdda1", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 9, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 43.3, "profit_loss": -3400, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 43.3, "tickets": 60, "payout": 2600} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0056a73a947173c4`／Learning State `62fda143841f`</sub>
