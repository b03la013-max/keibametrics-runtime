# 2026-12-04 OHI_07 詳細反省（自動・実購入なし）

- 公式着順：2-6-1-4-3（上位3頭 [2, 6, 1]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 5／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 600／返還 0／払戻 1050／損益 450／PFS 175.0%
- 参照：{"revision": "OHI_07.r2", "ticket_sha256": "463b7026c0e817d83f9529c6ae18b92ea62d969707de3436db93d9243fad277b", "frozen_at": "2026-12-04T17:00:08.822926+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 5900／返還 0／払戻 4470／損益 -1430／PFS 75.8%
- 参照：{"final_receipt_sha256": "10fd7f70bcf7a6c280dfb87894d846d2696798ae559f532f2dfced8c5eefd5e7", "result_receipt_sha256": "c5eccfe859205494998020afa832ff6a75810ef8f89e5f1332811b091443fdc8", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4b8a52d91b7eee5103a30cefe10e6598079ee4126e27f4432449490888d0054b", "signed_final_ticket_count": 48, "signed_final_total_investment": 4800, "signed_final_settlement": {"invest": 4800, "refund": 0, "effective_invest": 4800, "payout": 4470, "pfs": 93.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T08:37:07.190681+00:00", "source_receipt_sha256": "5ebe8c7333a1254e88f7cf703078f57927eabb59581503cb2fd713901fd76a31", "signed_final_at": "2026-12-04T08:37:15.947864+00:00", "delivered_ticket_sha256": "5985053facb796c9a51664bc15018d3452c141c4b41001714d19c54d07a3d5ac", "settled_ticket_sha256": "10fd7f70bcf7a6c280dfb87894d846d2696798ae559f532f2dfced8c5eefd5e7"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（アイビーフレイア）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 6, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 75.8, "profit_loss": -1430, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 59} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 75.8, "tickets": 59, "payout": 4470} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5a30997814e0b926`／Learning State `3a0976d9932b`</sub>
