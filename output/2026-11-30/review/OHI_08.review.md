# 2026-11-30 OHI_08 詳細反省（自動・実購入なし）

- 公式着順：8-11-2-10-13（上位3頭 [8, 11, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 140／損益 -560／PFS 20.0%
- 参照：{"revision": "OHI_08.r2", "ticket_sha256": "5d1d6182138598f748c9a36cb73bb81d853b81baf169c7585517895b0ab53ef5", "frozen_at": "2026-11-30T17:25:47.550223+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 190／損益 -5810／PFS 3.2%
- 参照：{"final_receipt_sha256": "12683c7a83f942f97b470d3706d203e60a532ad0ddb8cc5985af7c64c6df3758", "result_receipt_sha256": "fd2e6b74c124d952f784a097ac1265cc2e8b3ad8e684b1dae9053a3ea59143ce", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9943287f289d82568be0d9cd65f819f166362f7f62ded1f84d107d0135bc9bdf", "signed_final_ticket_count": 168, "signed_final_total_investment": 16800, "signed_final_settlement": {"invest": 16800, "refund": 0, "effective_invest": 16800, "payout": 2410, "pfs": 14.3}, "effective_revision": "REVISION_1", "source_at": "2026-11-30T08:30:18.929943+00:00", "source_receipt_sha256": "c4da7510fb0dc24e1a13fbf46406bf26300681e7aba99b31f8d006ddadd19e99", "signed_final_at": "2026-11-30T08:30:32.202216+00:00", "delivered_ticket_sha256": "01e8ea8bcac705ed523eb38070c2803dd394901f81d7bc0d858ce40c47f76c3f", "settled_ticket_sha256": "12683c7a83f942f97b470d3706d203e60a532ad0ddb8cc5985af7c64c6df3758"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 11, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 3.2, "profit_loss": -5810, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 3.2, "tickets": 60, "payout": 190} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d19d4264db641e10`／Learning State `4aeb637e576a`</sub>
