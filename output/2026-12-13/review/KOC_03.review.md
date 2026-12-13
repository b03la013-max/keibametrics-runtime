# 2026-12-13 KOC_03 詳細反省（自動・実購入なし）

- 公式着順：9-8-1-6-5（上位3頭 [9, 8, 1]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 5；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_03.r2", "ticket_sha256": "ecc29425b7ffbb7b46a9d8817075451ae6581355a7ce2f95ca99a35aedd290c0", "frozen_at": "2026-12-13T15:22:20.670049+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1310／損益 -1690／PFS 43.7%
- 参照：{"final_receipt_sha256": "edc8053976feed0cbada1e006376f9739585106e9f4aaf7e43367e2daafa235d", "result_receipt_sha256": "1f925dc70c632dec1b8b49cc94522bafad518e89ce4b642478d1d1799faea900", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0e165eccc274f5ab763e7d4fc61ca164b4cb91f76fdced7a8777833a79842fcd", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 7000, "pfs": 66.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T06:27:34.815668+00:00", "source_receipt_sha256": "c876ff37885d54030212b076c426174796808ef6ac828ebf2972704e19b9d286", "signed_final_at": "2026-12-13T06:27:46.023178+00:00", "delivered_ticket_sha256": "5effc98c09b9cd867be8826a5289edcf5a6c7307c3ef49b8c75b710651bf7bcd", "settled_ticket_sha256": "edc8053976feed0cbada1e006376f9739585106e9f4aaf7e43367e2daafa235d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 2, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 8, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 43.7, "profit_loss": -1690, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 43.7, "tickets": 30, "payout": 1310} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d2b869366581fbec`／Learning State `9bc9ff347d95`</sub>
