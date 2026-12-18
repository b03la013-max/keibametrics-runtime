# 2026-12-18 KSM_01 詳細反省（自動・実購入なし）

- 公式着順：2-7-5-6-1（上位3頭 [2, 7, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1010／損益 -590／PFS 63.1%
- 参照：{"revision": "KSM_01.r2", "ticket_sha256": "5fae95e9d48de7a4bc651e3c066ab8ba22413925130c7ebce565aa581dc55cbe", "frozen_at": "2026-12-18T09:40:13.937827+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 720／損益 -5280／PFS 12.0%
- 参照：{"final_receipt_sha256": "4d82dd005f843fe5e56db5d5991db25e2cfd8897fae30380977504f1aae2ea4a", "result_receipt_sha256": "20aff93243b1c8dfa22af39016bd1d48e67a6098a5c17914458a59b7d16ac1ef", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9d86c1e3a4b8c8ad53050058d4cacf40671ea5f23ca5c2b966071ecfb8973017", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 720, "pfs": 8.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T01:17:09.247481+00:00", "source_receipt_sha256": "c667f95a086770cc8495e2974c67eb6d098bea2e7fa0e46fe95f6048df159a4a", "signed_final_at": "2026-12-18T01:17:20.066229+00:00", "delivered_ticket_sha256": "1bcf4e5cf17d869c784f4872f3f3d1e9f0178b6e8e095c400f2c633dce5c6ebf", "settled_ticket_sha256": "4d82dd005f843fe5e56db5d5991db25e2cfd8897fae30380977504f1aae2ea4a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 2, "SRI-L": 3, "T3I-L": 5, "HPI-L": 3}, "ruled_neutral_share": 0.074} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（オセアフェアモント）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 7, 5], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 12.0, "profit_loss": -5280, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 12.0, "tickets": 60, "payout": 720} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c406248f56fc4218`／Learning State `8ee2060cf8be`</sub>
