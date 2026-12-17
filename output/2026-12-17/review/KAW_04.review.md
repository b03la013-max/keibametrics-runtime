# 2026-12-17 KAW_04 詳細反省（自動・実購入なし）

- 公式着順：6-10-9-7-11（上位3頭 [6, 10, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_04.r2", "ticket_sha256": "2f227e56529f550ad3b724cf781dd0ec0237b16f8ba735c0d21313245949ccd2", "frozen_at": "2026-12-17T15:48:20.311118+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 460／損益 -2540／PFS 15.3%
- 参照：{"final_receipt_sha256": "be0bdfed56624ecb1f344da819b15734de62d71eb3bbb298a1b198cbfa1a775a", "result_receipt_sha256": "9132635efc71ed3ddef65960cc7c65c5c36cd690b2064fd5351b648bae9e1a3c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4530a198b92e3af9359290300ab0ead00cf0962dbe3e6600a369b2173bad8a51", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2980, "pfs": 20.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T07:17:12.075655+00:00", "source_receipt_sha256": "faccf27772bd35faebb1f7ab2bac475638cc4b5d0390f240cff2c75b4fa97062", "signed_final_at": "2026-12-17T07:17:56.793569+00:00", "delivered_ticket_sha256": "b6e9332db49b76e8d1ab98226a5292dcb294279e933d485ed1a430b908dc892f", "settled_ticket_sha256": "be0bdfed56624ecb1f344da819b15734de62d71eb3bbb298a1b198cbfa1a775a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 15.3, "profit_loss": -2540, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 15.3, "tickets": 30, "payout": 460} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `07cd79b7e0d286f1`／Learning State `1cc5a040bb60`</sub>
