# 2026-12-07 SAG_10 詳細反省（自動・実購入なし）

- 公式着順：8-7-5-9-3（上位3頭 [8, 7, 5]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 8／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_10.r2", "ticket_sha256": "0a17b1b45a148c9179e2e8cdb50421096218e339223dad1a1868603709ace75e", "frozen_at": "2026-12-07T18:45:16.123616+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 3810／損益 -2190／PFS 63.5%
- 参照：{"final_receipt_sha256": "ef5ea11bfee7d8742eaddda75058a19bf938462fed7874259b7dcd3b5cb00c6a", "result_receipt_sha256": "a124178fa669a0ef34ab5ba156402dafdf9def686044d44d7170c1813754dbb6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "593c7ca24cbfe020d07ccb4cdc51c382e0afdf5373772948af7a6de4499bd220", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 3810, "pfs": 28.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T09:48:18.519525+00:00", "source_receipt_sha256": "ac63dc1cb1cbe794493a30b02e70ad9395e0a04a36bcefaa971428c4e8e27146", "signed_final_at": "2026-12-07T09:48:30.551477+00:00", "delivered_ticket_sha256": "9b10ab57fc5d4f5b6305492d65bf2a82c17f51b0f6030c6687234f4932347827", "settled_ticket_sha256": "ef5ea11bfee7d8742eaddda75058a19bf938462fed7874259b7dcd3b5cb00c6a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ジーティーレイナ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 7, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 63.5, "profit_loss": -2190, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 63.5, "tickets": 60, "payout": 3810} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `593bfc4e9145d49b`／Learning State `655c6f54fc43`</sub>
