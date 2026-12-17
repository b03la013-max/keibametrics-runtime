# 2026-12-17 KSM_10 詳細反省（自動・実購入なし）

- 公式着順：4-7-2-6-3（上位3頭 [4, 7, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 5／2着 6／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_10.r2", "ticket_sha256": "90b0cf8c0184649ebccf0ba3b3281d25e92fe6d4d7cbed2c69eeb75ea9413d0e", "frozen_at": "2026-12-17T14:56:07.346509+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "1623b871892fcb96078e1ccbbcad29603223486f2ca63925faa6e8afa8ac0c01", "result_receipt_sha256": "cf3007f389f0296c68cab9dabb19d5025a81b1a3c32f93d57dc1c8b2e24996bd", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "57262af7da278c86399d521c21e8ad9df5b133d604a684a382ff72188d34236c", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 146220, "pfs": 1392.6}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T06:32:10.443798+00:00", "source_receipt_sha256": "df677405e3966743eb52c6e7babf701001ec6ee1fa8049f85f739cd5efaca810", "signed_final_at": "2026-12-17T06:32:32.572479+00:00", "delivered_ticket_sha256": "366e392cbfd3c24845f2d08be9c34c31f9d64d73bb7cb35f17299fcb32718a8a", "settled_ticket_sha256": "1623b871892fcb96078e1ccbbcad29603223486f2ca63925faa6e8afa8ac0c01"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 7, 2], "rescues": [], "supports": ["P3_ROLE_CONFIRMED", "ORDERED_PAIR_CONFIRMED"] |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | {"status": "PASS", "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": true, "ordered_exact_ticket_coverag | >=30 races: MEC ordered-pair coverage already complete when roles hit | audit MEC coverage on frozen FINALs where W/P2 hit | ordered-pair conversion rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8efc40c421d5da58`／Learning State `550119117792`</sub>
