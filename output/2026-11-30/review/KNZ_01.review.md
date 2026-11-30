# 2026-11-30 KNZ_01 詳細反省（自動・実購入なし）

- 公式着順：10-4-3-2-8（上位3頭 [10, 4, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 10；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KNZ_01.r2", "ticket_sha256": "38e2b900003c1ca7f37e3832f31f7d2c2a596c6a4c5510a256be27021f62f261", "frozen_at": "2026-11-30T11:55:09.781851+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 10；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 440／損益 -5560／PFS 7.3%
- 参照：{"final_receipt_sha256": "3a89f2d9eaacaa9df0d585c8dce9207f54de8c6ff50434d559a43f839f37a993", "result_receipt_sha256": "cfcfe7b315503126bb194a376c10c6cd66f08f51a17a887def80d7ae55594196", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f20994a43589357d754263524d7fbe54a08bb9eed1c9f5832575debbfcf4dd75", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1190, "pfs": 9.0}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T03:31:16.758754+00:00", "source_receipt_sha256": "00a9c228c8c560ed0365a565d25be8e347d75fb9027c1f94c30c96ba02bc0b42", "signed_final_at": "2026-11-30T03:31:28.049513+00:00", "delivered_ticket_sha256": "98ffc3b76ee82d7e19c2d1704caf8da413ca9b4111ca94018e1477914e852e42", "settled_ticket_sha256": "3a89f2d9eaacaa9df0d585c8dce9207f54de8c6ff50434d559a43f839f37a993"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（グスタフ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 4, 3], "rescues": ["PAIR_THIRD_RESCUE"], "supports": ["WINNER_ROLE_C |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 7.3, "profit_loss": -5560, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 7.3, "tickets": 60, "payout": 440} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `14dd25e7da334769`／Learning State `2061a81021bd`</sub>
