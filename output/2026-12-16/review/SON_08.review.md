# 2026-12-16 SON_08 詳細反省（自動・実購入なし）

- 公式着順：10-12-5-7-8（上位3頭 [10, 12, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 8／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 130／損益 -570／PFS 18.6%
- 参照：{"revision": "SON_08.r2", "ticket_sha256": "9860fd7f4fb3bbfcc078786f53483db02bf052cd849843f5bd9d062c6d359ac5", "frozen_at": "2026-12-16T13:39:16.027778+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 5／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 220／損益 -2780／PFS 7.3%
- 参照：{"final_receipt_sha256": "b8f4b5a80dcf2e9fffbb0c1a80b5ab6267ac270b39fa7f0f03d84f0a837a9a41", "result_receipt_sha256": "ecb4ec61ec5df244f7352d32ac396bb18c53809735f38a179edc89e21cfe72a8", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5c79c3a986adcc6dafc639c05920427309d73acfa6d2144a23af849872d30d9e", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 2140, "pfs": 13.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T04:44:43.330817+00:00", "source_receipt_sha256": "64b8c90690606904bf4a54fc2f72cc28d20cde19b187dbad2f886b4aba2a591c", "signed_final_at": "2026-12-16T04:44:57.430724+00:00", "delivered_ticket_sha256": "bc7d79570721b6525c2d76998170ede0de1f9c545b20fbe1bbea7bd536cea76a", "settled_ticket_sha256": "b8f4b5a80dcf2e9fffbb0c1a80b5ab6267ac270b39fa7f0f03d84f0a837a9a41"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 5, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 12, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 7.3, "profit_loss": -2780, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 7.3, "tickets": 30, "payout": 220} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5208d8feb8b8ae38`／Learning State `cb36902083e0`</sub>
