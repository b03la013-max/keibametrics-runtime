# 2026-12-14 KAW_09 詳細反省（自動・実購入なし）

- 公式着順：8-6-5-9-3（上位3頭 [8, 6, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1230／損益 -370／PFS 76.9%
- 参照：{"revision": "KAW_09.r2", "ticket_sha256": "d663b2e353b774cf3ef3171ee0c092f63ab055be1d4292a127de5a42cef58edc", "frozen_at": "2026-12-14T18:21:10.602452+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 2060／損益 -940／PFS 68.7%
- 参照：{"final_receipt_sha256": "0c54fd00d81ae6c8c502f2abd487024dec05deb7ddf247f6cc636ccdaa25fdc3", "result_receipt_sha256": "988173984ed7a28b250f3c68ad6493e5cb2e86c938d30a6c0e051e631e2be0b1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bb38eced5fac4fd458a9d484834c9203a0c03ee7bd0b6dad63ef9371e70038b9", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2060, "pfs": 15.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T09:24:20.043452+00:00", "source_receipt_sha256": "9de2b0231f8526c9057af8ca6dc0c7a436912b4de7d0d4848dfbf89247cc5acb", "signed_final_at": "2026-12-14T09:24:33.382643+00:00", "delivered_ticket_sha256": "6f705c29ded158761cc1037277b32c94aa65f8a8df24950b218ddfeda36f4b02", "settled_ticket_sha256": "0c54fd00d81ae6c8c502f2abd487024dec05deb7ddf247f6cc636ccdaa25fdc3"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 6, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 68.7, "profit_loss": -940, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 68.7, "tickets": 30, "payout": 2060} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e9cd19dab5d7f4dd`／Learning State `0ddb50bc6835`</sub>
