# 2026-12-13 KNZ_01 詳細反省（自動・実購入なし）

- 公式着順：1-3-4-6-2（上位3頭 [1, 3, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1720／損益 120／PFS 107.5%
- 参照：{"revision": "KNZ_01.r2", "ticket_sha256": "b970376693671cdbc2645673d955c6a69bebb2500bbeb69fc8daab71c6bf5ce8", "frozen_at": "2026-12-13T12:38:24.343116+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1290／損益 -1710／PFS 43.0%
- 参照：{"final_receipt_sha256": "0a2853e6964285cca9789628f7408975ec281c2f7c50f0678831562aa3bb1170", "result_receipt_sha256": "b6bd4c81540b1e33b302e90f23cc6372c34d48aac16aae0c8b191868e7fe5a29", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "188adaf8cbff467d8751d040eeb6e284f4a23d8cadc826978c5d407d1f554269", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1290, "pfs": 14.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T03:42:28.683887+00:00", "source_receipt_sha256": "a7c10cc4a02a1494cb1c89d26d45f31e835c1378f559e86478e29c893f9c809e", "signed_final_at": "2026-12-13T03:42:39.643398+00:00", "delivered_ticket_sha256": "cc91e8a017a6925ffd67ba814a41732f180e68007cf6d3bbf361307700f8a9c7", "settled_ticket_sha256": "0a2853e6964285cca9789628f7408975ec281c2f7c50f0678831562aa3bb1170"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.074} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 3, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 43.0, "profit_loss": -1710, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 43.0, "tickets": 30, "payout": 1290} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7d381c5ac49b451f`／Learning State `ecbe1784cb10`</sub>
