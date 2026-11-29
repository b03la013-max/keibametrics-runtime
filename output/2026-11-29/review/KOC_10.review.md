# 2026-11-29 KOC_10 詳細反省（自動・実購入なし）

- 公式着順：2-5-8-3-1（上位3頭 [2, 5, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2000／損益 1300／PFS 285.7%
- 参照：{"revision": "KOC_10.r2", "ticket_sha256": "9caba798c407e9116f0532045749ab0bcc0fc1065eae26a5cff2e2f0a494899f", "frozen_at": "2026-11-29T19:05:18.058291+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 690／損益 -5310／PFS 11.5%
- 参照：{"final_receipt_sha256": "bdd9419f287e90726b90853d9aff664bbc80baf16e24ae2754cb29b55ac4c87d", "result_receipt_sha256": "cbea41ed3ef8a0fc178b41ae972a3741ecc6decc2dec90bd8808e7802eb0518f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "79d804b1742fb1e58be9e3670a0992a14c520c63394485fdc0da21578acf6568", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 4390, "pfs": 48.8}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T10:40:07.180331+00:00", "source_receipt_sha256": "30d9ef515f4c34435f28e5239e4fadcc2bed227bb1ba8189ec3be14a7e3581eb", "signed_final_at": "2026-11-29T10:40:17.394626+00:00", "delivered_ticket_sha256": "ca07317029214ae7bacd617d12e48dbdc4898b127ca94d9dd129a6de9a588f54", "settled_ticket_sha256": "bdd9419f287e90726b90853d9aff664bbc80baf16e24ae2754cb29b55ac4c87d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 11.5, "profit_loss": -5310, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 11.5, "tickets": 60, "payout": 690} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `51ecc06a0b5e16e3`／Learning State `1f1a9281acf5`</sub>
