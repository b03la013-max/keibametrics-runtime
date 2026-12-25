# 2026-12-25 KNZ_09 詳細反省（自動・実購入なし）

- 公式着順：10-7-3-11-8（上位3頭 [10, 7, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 8／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 580／損益 -120／PFS 82.9%
- 参照：{"revision": "KNZ_09.r2", "ticket_sha256": "b39706d9620b8c5de3b2260fa38105b50f61e813952026a0e6b3bf3213036799", "frozen_at": "2026-12-25T16:07:08.296700+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1930／損益 -1070／PFS 64.3%
- 参照：{"final_receipt_sha256": "a2f5f876f840967a6bb01e73bbe5a885a75bee5b119589ecff981749b8e09dc8", "result_receipt_sha256": "ccd6496c8670c290f64186dc3b1b09a166713f0e1ab66b71bffae5e13a714449", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "3519916e872d26454479b93296168dab52821df01c0723026614b83c7e706399", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 4600, "pfs": 29.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T07:10:17.685966+00:00", "source_receipt_sha256": "30ed4fa1e4fdb4e7374f29b86463716492dc43677115fd0b181d260de719326f", "signed_final_at": "2026-12-25T07:10:31.458322+00:00", "delivered_ticket_sha256": "16aa7dec67d68bb1a94e030c83b18f4206341fd3f657c3141b03e7eb1e4aa016", "settled_ticket_sha256": "a2f5f876f840967a6bb01e73bbe5a885a75bee5b119589ecff981749b8e09dc8", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ブルーメリー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 7, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 64.3, "profit_loss": -1070, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 64.3, "tickets": 30, "payout": 1930} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8fac59192a0ac26f`／Learning State `744dffc1c574`</sub>
