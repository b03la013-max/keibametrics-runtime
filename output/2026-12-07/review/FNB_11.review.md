# 2026-12-07 FNB_11 詳細反省（自動・実購入なし）

- 公式着順：14-10-7-9-11（上位3頭 [14, 10, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 2／3着 7；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_11.r2", "ticket_sha256": "7f6e21a647e365e0f67ad025e36de389e8e02b88fb6531ff068675bf3a301963", "frozen_at": "2026-12-07T19:30:49.394876+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 11；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 3560／損益 -2440／PFS 59.3%
- 参照：{"final_receipt_sha256": "a6f8a031977a0eb073d88f39a4b462b79aa2d64643639a4554527cd4d9fb1ff3", "result_receipt_sha256": "af859b5c60787924a5bc056ffbb03b61d29e1d1af1afe4797b9affd543937957", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bfb5fc4493be0ff0a7c19b6a56fb5414bb8215c9cdf99a7569bba078d71bbff7", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 10530, "pfs": 58.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T10:35:06.992523+00:00", "source_receipt_sha256": "aab791b42f8aa187fd8e0088f02713adabec52b92ee04894e9504520b41c600f", "signed_final_at": "2026-12-07T10:35:22.418951+00:00", "delivered_ticket_sha256": "c17adf9116b5e55f8d223bc7553df502d372a9ca1c1192b35f0705919106665b", "settled_ticket_sha256": "a6f8a031977a0eb073d88f39a4b462b79aa2d64643639a4554527cd4d9fb1ff3"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 4, "SRI-L": 5, "T3I-L": 2, "HPI-L": 4}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 11, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [14, 10, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 59.3, "profit_loss": -2440, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 59.3, "tickets": 60, "payout": 3560} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7151569dfdcb1cf8`／Learning State `4c8abadf8750`</sub>
