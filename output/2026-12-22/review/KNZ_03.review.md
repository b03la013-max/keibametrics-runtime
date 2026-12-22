# 2026-12-22 KNZ_03 詳細反省（自動・実購入なし）

- 公式着順：3-1-4-5-10（上位3頭 [3, 1, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 790／損益 90／PFS 112.9%
- 参照：{"revision": "KNZ_03.r2", "ticket_sha256": "780f81f049030aa8f366f427f02ac59b04b3d16b1d4f4c6375d89a26a22a2fa0", "frozen_at": "2026-12-22T12:52:29.387287+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2420／損益 -3580／PFS 40.3%
- 参照：{"final_receipt_sha256": "f3b50731633b1eb457cb835bc91a719f6722d207a2bc1b034cedea1fe681d902", "result_receipt_sha256": "04ee66da041b17b01c492b27381759827c150fb7ac756e8a3976fdf528ed793a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "41f636b0fa01fba2cd2f99b0f9b618181d5991b5b790a3c4c792f7d40a9b75f0", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1750, "pfs": 13.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T03:54:46.012213+00:00", "source_receipt_sha256": "269982858ec128cca62652999afd521757165caa7e5d15fd6773e712a09f250c", "signed_final_at": "2026-12-22T03:55:11.350889+00:00", "delivered_ticket_sha256": "157f653b66ba51dbc357a543ff40e1a7b8bf1c68a7a61635c1c6ab4fbe266f74", "settled_ticket_sha256": "f3b50731633b1eb457cb835bc91a719f6722d207a2bc1b034cedea1fe681d902"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（インディクイーン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 1, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 40.3, "profit_loss": -3580, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 40.3, "tickets": 60, "payout": 2420} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bb220ba4685f3cf2`／Learning State `4a28a0a56b38`</sub>
