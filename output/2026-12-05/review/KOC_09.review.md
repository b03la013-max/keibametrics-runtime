# 2026-12-05 KOC_09 詳細反省（自動・実購入なし）

- 公式着順：7-9-8-4-5（上位3頭 [7, 9, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered

## PAPER

- 1着の事前順位 3／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_09.r2", "ticket_sha256": "d608b5c41c9e3e62c93d5c216e7baee156e46f9d5a2f10b01ea7f2a12aee25c5", "frozen_at": "2026-12-05T18:35:13.519637+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 None／返還 None／払戻 None／損益 None／PFS None%
- 参照：{"final_receipt_sha256": "e5e23883b78f5166fd1baf24da445ff5be430787cd0758e7a596812ba49b2b79", "result_receipt_sha256": null, "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6fd66a7d79cc1732b745a7f5672dc7caf9c6ee6744b50c42dcf364f82703adc9", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": null, "effective_revision": "REVISION_2", "source_at": "2026-12-05T10:10:14.230293+00:00", "source_receipt_sha256": "1ccafde9639a8c0a386118e482dfb896179451687500d0ea8b96db4f1cfed2b8", "signed_final_at": "2026-12-05T10:10:26.249103+00:00", "delivered_ticket_sha256": "beda89782b4682a5d8714a7f4c4b046ad6ada8ec2f077b5e16b264ebf765f39b", "settled_ticket_sha256": null}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | UNKNOWN | {"research_krs": ["KOC_09.r2"]} |
| TICKET | ISSUE | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | UNKNOWN | {"pfs": null, "profit_loss": null, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": null, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | "automatic review krs.post_result_evaluation = NOT_AVAILABLE (utility not frozen in FINAL)" | next formal races carry krs_prediction_utility in the FINAL package | check FINAL package krs_prediction_utility_shadow presence | KRS evaluation availability rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8bfdc44d6ac5a6e1`／Learning State ``</sub>
