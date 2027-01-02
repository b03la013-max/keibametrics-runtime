# 2027-01-02 NGY_05 詳細反省（自動・実購入なし）

- 公式着順：1-9-7-3-5（上位3頭 [1, 9, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 3／2着 2／3着 7；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_05.r2", "ticket_sha256": "e034d837de809180c82f439c3739773da329e7fe3f27d8d39f493b60d9659a92", "frozen_at": "2027-01-02T14:00:23.988935+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 11；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "106e8ce48b42bb7ee28df40511f1710d2532bfe37b0b3f33fd695ac6bc01a171", "result_receipt_sha256": "2df3892b56920c353ac9333c14239dd4700968a5ec6adcb59c5bb1c87d730e22", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9882cb80d6b092f2ee92b4a9e62f229e346b692e58caa4172b63acc261c5c300", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 3610, "pfs": 25.1}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T05:03:53.959456+00:00", "source_receipt_sha256": "35fafe8a39310bcffdb93ba04006ca1fc6cf06666d67e1e4055fc2a74e2c5d42", "signed_final_at": "2027-01-02T05:04:07.439046+00:00", "delivered_ticket_sha256": "7c729619095911726d6d45f479a80343d1c4f351275ed4586460754834ab0010", "settled_ticket_sha256": "106e8ce48b42bb7ee28df40511f1710d2532bfe37b0b3f33fd695ac6bc01a171", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 4, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 11, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 9, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | {"status": "PASS", "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": true, "ordered_exact_ticket_coverag | >=30 races: MEC ordered-pair coverage already complete when roles hit | audit MEC coverage on frozen FINALs where W/P2 hit | ordered-pair conversion rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b415b2cfda8ad4ec`／Learning State `d2740b1c5ae8`</sub>
