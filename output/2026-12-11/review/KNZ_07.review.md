# 2026-12-11 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：8-3-7-4-5（上位3頭 [8, 3, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 830／損益 -770／PFS 51.9%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "19f83dee54007b650bdb589a66f8b093d2afe110fff73ffa034e529faf9efad3", "frozen_at": "2026-12-11T17:31:23.877800+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 590／損益 -2410／PFS 19.7%
- 参照：{"final_receipt_sha256": "bceb9820f033b49cf1a2eae875b4bb44e2a049e74f5bdbf6e742c33293948b4d", "result_receipt_sha256": "36620cc5ff1aedc2451234beb21d535f4858ab540908ffb8941585fe01f0278a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "449ca643c2a42d2ca88415c8861d41f8a470ae61e99d8b0949957b0be1ff0392", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 590, "pfs": 6.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T08:33:40.581223+00:00", "source_receipt_sha256": "dce8c4b58c402bf07234a1d057b1f898b4b94fdd9933d4ceed0f73ea7028a389", "signed_final_at": "2026-12-11T08:33:51.088607+00:00", "delivered_ticket_sha256": "8f93090a5b79c17ef094d4d4231430df126aa1bb006091188da3af9f48470d4a", "settled_ticket_sha256": "bceb9820f033b49cf1a2eae875b4bb44e2a049e74f5bdbf6e742c33293948b4d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [2]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 3, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 19.7, "profit_loss": -2410, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 19.7, "tickets": 30, "payout": 590} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `dd104779c6df5e63`／Learning State `63e414ba1687`</sub>
