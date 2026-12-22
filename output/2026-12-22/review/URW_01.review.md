# 2026-12-22 URW_01 詳細反省（自動・実購入なし）

- 公式着順：9-8-6-3-5（上位3頭 [9, 8, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 8／2着 6／3着 7；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 1000／返還 0／払戻 0／損益 -1000／PFS 0.0%
- 参照：{"revision": "URW_01.r2", "ticket_sha256": "3e596364f3ecba61c8d501a4493a2b92d141da2effb73b6cfc3109b4a97c1d7c", "frozen_at": "2026-12-22T11:47:04.002187+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1950／損益 -4050／PFS 32.5%
- 参照：{"final_receipt_sha256": "20b0637c712a00051b64328b34f358d3b43c34548c2466bd0704f9e5fab261cf", "result_receipt_sha256": "d26c2a2ba06122f761bd5bcc0deeba0b8130a09c52e57d0b9acfa4e5a4717cf6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "06ac06910a214f36a1b6669d326ba21ea95e6ee18bf6eb652aa5a75bd189128a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 16010, "pfs": 111.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T02:50:16.952952+00:00", "source_receipt_sha256": "632391c8bf596140b4b1378be014030fecc9688012f71fb040697dfdcf72097a", "signed_final_at": "2026-12-22T02:50:30.559093+00:00", "delivered_ticket_sha256": "8a74b5e0f48cc781470a87f42cf5a7c81e68285c70cf01e02effab99d720d844", "settled_ticket_sha256": "20b0637c712a00051b64328b34f358d3b43c34548c2466bd0704f9e5fab261cf"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [1]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 8, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 32.5, "profit_loss": -4050, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 32.5, "tickets": 60, "payout": 1950} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `da38dd5e37db7a3b`／Learning State `9c5cfafdd220`</sub>
