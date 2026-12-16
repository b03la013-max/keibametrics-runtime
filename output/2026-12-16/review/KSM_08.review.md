# 2026-12-16 KSM_08 詳細反省（自動・実購入なし）

- 公式着順：3-4-6-1-5（上位3頭 [3, 4, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 3／2着 4／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_08.r2", "ticket_sha256": "fa6aa9580d9a34eaf7df93aa98ba0aae833a8f24beae917a2f49f9162a1efe98", "frozen_at": "2026-12-16T13:52:21.621911+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "a12877f06231477e3237ed591b655b20ee72c72b6e67bcc75a64f4e403ab4bdb", "result_receipt_sha256": "140839d6878ce01695b34d16b94b208fdba7180f5a4b51ef58a40a87628505da", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5eded418a47f2caab730d3c663a68b86fc8eec92001793edce1434a7e6f892b3", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 4650, "pfs": 44.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T04:54:34.967623+00:00", "source_receipt_sha256": "0ace2d061bb052fbd74a292a9e7a1d769db05c329f6ae41d4347168d6b3a9251", "signed_final_at": "2026-12-16T04:54:47.065429+00:00", "delivered_ticket_sha256": "28f62c19bdf6cbcc148ee3393f3f2ced036f1e95473f9ddec06ba9eb56c69444", "settled_ticket_sha256": "a12877f06231477e3237ed591b655b20ee72c72b6e67bcc75a64f4e403ab4bdb"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 4, "SRI-L": 3, "T3I-L": 1, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 4, 6], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": ["WINNER_ROLE_ |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | {"status": "PASS", "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": true, "ordered_exact_ticket_coverag | >=30 races: MEC ordered-pair coverage already complete when roles hit | audit MEC coverage on frozen FINALs where W/P2 hit | ordered-pair conversion rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b8eaf2fcd67f6408`／Learning State `748e31952c79`</sub>
