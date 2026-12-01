# 2026-12-01 MIZ_07 詳細反省（自動・実購入なし）

- 公式着順：1-6-7-9-4（上位3頭 [1, 6, 7]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 7／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_07.r2", "ticket_sha256": "08e94d6d67e9f97843686b3deb6f4db9e7f30ccda00e0b5ae0553a67826a48d7", "frozen_at": "2026-12-01T14:25:09.133204+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2560／損益 -3440／PFS 42.7%
- 参照：{"final_receipt_sha256": "96bae25151eac321863e16fd7b9ab3c6b671b6f0fd5a48b3c3288ada01fa4bcd", "result_receipt_sha256": "ea2a4d1ff97533fc422f9cac4b5386cfa57b24f0fefcd22a38b297dd3f273875", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "afb0cef24b3b1e5e11350b2a59856be4fe4c370bb753ef88fa5679f58f372a90", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 20290, "pfs": 193.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-01T05:27:36.009062+00:00", "source_receipt_sha256": "0803459d9622e96ce0dc57dd68c387acdf1b8873d260e8062d01844d191d5186", "signed_final_at": "2026-12-01T05:27:46.269143+00:00", "delivered_ticket_sha256": "afea2fbebf3f81a9e35cbbdd734a62b6ccd0d63721b9aecd2649484a3efe206e", "settled_ticket_sha256": "96bae25151eac321863e16fd7b9ab3c6b671b6f0fd5a48b3c3288ada01fa4bcd"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 6, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 42.7, "profit_loss": -3440, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 42.7, "tickets": 60, "payout": 2560} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `71debb64d6a38cc4`／Learning State `5e6ac03eeef0`</sub>
