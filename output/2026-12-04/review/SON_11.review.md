# 2026-12-04 SON_11 詳細反省（自動・実購入なし）

- 公式着順：11-7-10-5-12（上位3頭 [11, 7, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 190／損益 -510／PFS 27.1%
- 参照：{"revision": "SON_11.r2", "ticket_sha256": "d30b0841d85463e17b6875254894c56a6a72054690b7d23ec1426cee8222dfdd", "frozen_at": "2026-12-04T15:10:04.002842+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 9；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 450／損益 -5550／PFS 7.5%
- 参照：{"final_receipt_sha256": "3202cab64fda364cd04c022a04780374ad4d619ccc9da926f4e519fd0f982dc9", "result_receipt_sha256": "d1fc4da2decc096bb2a2395ff349da29fe0e28dcdb0e3a5bdeca0a27ff3e9b50", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5110d65df8d31666aa592a773945ebc9bba3950524a646e1d9e5a50898304b6c", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 4630, "pfs": 29.7}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T06:47:12.525902+00:00", "source_receipt_sha256": "76aa085cc0f479e146e94111b37401b7ca57009ee4538b23c97fbd01772aa6d3", "signed_final_at": "2026-12-04T06:47:26.042998+00:00", "delivered_ticket_sha256": "ff315ea6fb212048217db6fdc6941a97d2ab83d1ffe02f23ca9a7de553a34a0e", "settled_ticket_sha256": "3202cab64fda364cd04c022a04780374ad4d619ccc9da926f4e519fd0f982dc9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 7, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 7.5, "profit_loss": -5550, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 7.5, "tickets": 60, "payout": 450} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8a0a5e729b92a00c`／Learning State `4b756653447f`</sub>
