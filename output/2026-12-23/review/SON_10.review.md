# 2026-12-23 SON_10 詳細反省（自動・実購入なし）

- 公式着順：8-4-6-10-5（上位3頭 [8, 4, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 9；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 160／損益 -740／PFS 17.8%
- 参照：{"revision": "SON_10.r2", "ticket_sha256": "03bc7be40193485395288f260ac403d6abd3a5acc66cde15abbe4482e804e2bf", "frozen_at": "2026-12-23T14:52:20.768071+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 530／損益 -2470／PFS 17.7%
- 参照：{"final_receipt_sha256": "02906f111b1c6767bc69c4cb298a790657af075566db8db5bf57a37639dbcba6", "result_receipt_sha256": "6000113eb0488d0f68c8da173a01f2ebc3a3db8e421721fdb80f76d6bb3a49b9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "be6257bc02d1a412b3476451cc62d242d10748e20473242a1a8b56fb7c004d2d", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 5130, "pfs": 32.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T05:55:21.882717+00:00", "source_receipt_sha256": "233047bbd02e42210211cc17bb30551dec7fc8000bd5d4483a099ae3da0c49e2", "signed_final_at": "2026-12-23T05:55:31.685299+00:00", "delivered_ticket_sha256": "3e0ddae9258b92099adcc60159b68700a55b48d568dd8d7be0602b073fed67f4", "settled_ticket_sha256": "02906f111b1c6767bc69c4cb298a790657af075566db8db5bf57a37639dbcba6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.034} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 4, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 17.7, "profit_loss": -2470, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 17.7, "tickets": 30, "payout": 530} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e716c4c64819c20b`／Learning State `2dbe69ed0d2c`</sub>
