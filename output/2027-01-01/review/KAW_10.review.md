# 2027-01-01 KAW_10 詳細反省（自動・実購入なし）

- 公式着順：4-2-10-5-3（上位3頭 [4, 2, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 7；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 270／損益 -530／PFS 33.8%
- 参照：{"revision": "KAW_10.r2", "ticket_sha256": "94a92af7255a60549a3350def0199cb81a84993e749de79f1c1748d3a7ad6472", "frozen_at": "2027-01-01T15:19:49.071178+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5530／損益 -470／PFS 92.2%
- 参照：{"final_receipt_sha256": "63ec505f19463e274dfc5680641e3491d4453810dc9266f13f36be9c78942a44", "result_receipt_sha256": "ba8314808de0ba07d73bd1e8e3238c6d8e058b17d488d2407197a31abed4b0be", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0aa3e0cc6b7e4415e29e473bbfc1ad175b5075adc752aaf21c0e4be6df63b0d6", "signed_final_ticket_count": 168, "signed_final_total_investment": 16800, "signed_final_settlement": {"invest": 16800, "refund": 0, "effective_invest": 16800, "payout": 5530, "pfs": 32.9}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T06:28:07.103836+00:00", "source_receipt_sha256": "e57fb18670c6b7251d330f3e7dd5c7d24c84839928669d83b92bf33286cd0a74", "signed_final_at": "2027-01-01T06:28:17.242382+00:00", "delivered_ticket_sha256": "e762fe3d1232d36df43f161258941b1f201bdcb628ba907a81d1a802f1f91a27", "settled_ticket_sha256": "63ec505f19463e274dfc5680641e3491d4453810dc9266f13f36be9c78942a44", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 7, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 2, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 92.2, "profit_loss": -470, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 92.2, "tickets": 60, "payout": 5530} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3dc2fa6d64409931`／Learning State `aa9e472b95c9`</sub>
