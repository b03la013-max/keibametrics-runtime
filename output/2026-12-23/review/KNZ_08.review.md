# 2026-12-23 KNZ_08 詳細反省（自動・実購入なし）

- 公式着順：9-3-5-4-8（上位3頭 [9, 3, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 660／損益 -40／PFS 94.3%
- 参照：{"revision": "KNZ_08.r2", "ticket_sha256": "3eb63fcdac7d118cb3aaecf0cbc572a2220e19b2e8a9ed7be8fb23468fd990d5", "frozen_at": "2026-12-23T15:37:17.689411+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 710／損益 -2290／PFS 23.7%
- 参照：{"final_receipt_sha256": "6cfe20dc2e04b9256542064e0b4e5ec4a0f3feed5f65649fa65d961678060dc0", "result_receipt_sha256": "ae853d84dd1a0f3b2a80d824d6bb2ff9cda76e55a1724a1ae15f2bd92e945d34", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ad4ea733f9a40259170dc7edf8c3492733c9c95541ff0ae7019e326724a0e089", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1100, "pfs": 8.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T06:39:21.182770+00:00", "source_receipt_sha256": "df5f7bf76ad97fbe5da06a2329705b8d5c2fadaad5dfc2491e68aa6046be0668", "signed_final_at": "2026-12-23T06:39:28.872755+00:00", "delivered_ticket_sha256": "c46d7a9b648aa91264ed5a1df2770390d10fcf53ddde45ae56103a724cc54a37", "settled_ticket_sha256": "6cfe20dc2e04b9256542064e0b4e5ec4a0f3feed5f65649fa65d961678060dc0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（アクアマイスター）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 3, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 23.7, "profit_loss": -2290, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.7, "tickets": 30, "payout": 710} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3ded95dd2659a520`／Learning State `91ea1f38526b`</sub>
