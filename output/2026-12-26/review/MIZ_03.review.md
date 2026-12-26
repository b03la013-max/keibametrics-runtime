# 2026-12-26 MIZ_03 詳細反省（自動・実購入なし）

- 公式着順：7-6-11-9-5（上位3頭 [7, 6, 11]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1530／損益 -70／PFS 95.6%
- 参照：{"revision": "MIZ_03.r2", "ticket_sha256": "aa29522a355f993c77a4efc86becb921e665a29feafa1060810651dfa5b988a5", "frozen_at": "2026-12-26T11:07:21.233570+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 170／損益 -5830／PFS 2.8%
- 参照：{"final_receipt_sha256": "52e87429f255efe425306e0c2c01a585c35a1f677e40df33eec7b36acc617aeb", "result_receipt_sha256": "b47eda74c9343319013f3c8e81aed1cead6d715424744cfc9a0bef2f6b864994", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "21c1197f66c18239c05307cedbb435f018c4f40a65f3e02f5e387bdf48608404", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 1010, "pfs": 7.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T02:12:37.695865+00:00", "source_receipt_sha256": "caab555464a8584d4638e91791160df673bddf14322f09bb8c858fb590479aa6", "signed_final_at": "2026-12-26T02:12:51.355876+00:00", "delivered_ticket_sha256": "2b59d6348c82fca813122ba63a9f174c0e77807e4c64c0fb04ff42b4c24970c6", "settled_ticket_sha256": "52e87429f255efe425306e0c2c01a585c35a1f677e40df33eec7b36acc617aeb", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 5, "HPI-L": 7}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（リトルコリンズ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 6, 11], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 2.8, "profit_loss": -5830, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 2.8, "tickets": 60, "payout": 170} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7d57a8a8248a37be`／Learning State `579dab4517a1`</sub>
