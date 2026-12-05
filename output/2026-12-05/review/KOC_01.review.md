# 2026-12-05 KOC_01 詳細反省（自動・実購入なし）

- 公式着順：3-7-1-4-5（上位3頭 [3, 7, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 5／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_01.r2", "ticket_sha256": "8b59520da224e17c9266eb1c3ada7bad18a49d79e432d3133715df1a745bc17d", "frozen_at": "2026-12-05T14:05:01.545495+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 38030／損益 32030／PFS 633.8%
- 参照：{"final_receipt_sha256": "b2fe920a2562b5d73815b3e37ef9a0ef661db67cd072c5f708bbd0cb948d759a", "result_receipt_sha256": "0373fe44997f4663b22651a03e7cc967c4313e3557872046b144646306fac18c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "12a251e345d6ddbeef686917450e1601337d9e4701be4e1dcc16d6cdc85936c4", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 38030, "pfs": 362.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-05T05:08:12.438596+00:00", "source_receipt_sha256": "a271ef3dc7e2fb5b716c20711a32c9dfec40eaed24c24d6120ae7e2f87270e32", "signed_final_at": "2026-12-05T05:08:22.726271+00:00", "delivered_ticket_sha256": "0e011f1192af271b741a932bbbf18cae0bf0fc773d79eb523d014ce9d0dc0e85", "settled_ticket_sha256": "b2fe920a2562b5d73815b3e37ef9a0ef661db67cd072c5f708bbd0cb948d759a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（モルフェウス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 7, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 633.8, "profit_loss": 32030, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `55d3c0fabf1468a1`／Learning State `1a1b5fb6d0b4`</sub>
