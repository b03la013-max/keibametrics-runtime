# 2026-12-15 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：6-1-7-5-3（上位3頭 [6, 1, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 5／2着 2／3着 4；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "2e70e3451fb3c8da9f610ab2394892da85547bfc98e22b44512c7cd169b9c49a", "frozen_at": "2026-12-15T17:03:29.233359+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 8340／損益 5340／PFS 278.0%
- 参照：{"final_receipt_sha256": "7bde76a644965d53497626bbac2f98bf12c41eebc8093cb6f0e9bd60bc695c18", "result_receipt_sha256": "4514cddf0720149a69bf1096d54e0f650e08a312dbd556fa3798420eab9e0681", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f08f50a38e46baa811848ad19518f3990ad54b96b223e7ffe586beb3b7537711", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 8340, "pfs": 92.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T08:08:36.625590+00:00", "source_receipt_sha256": "a2606e20caf6f443ed3875eb61f93c7c391bc6de13879cb79427930d6345f54f", "signed_final_at": "2026-12-15T08:08:46.989622+00:00", "delivered_ticket_sha256": "d1f835da04d28a3a7dced04bc6999bc64c4025e05011c41dc580ef1c0e826312", "settled_ticket_sha256": "7bde76a644965d53497626bbac2f98bf12c41eebc8093cb6f0e9bd60bc695c18"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 1, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 278.0, "profit_loss": 5340, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9304e650305d8825`／Learning State `ebee28530397`</sub>
