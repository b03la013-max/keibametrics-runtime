# 2026-12-16 KSM_01 詳細反省（自動・実購入なし）

- 公式着順：4-1-5-8-3（上位3頭 [4, 1, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 5；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_01.r2", "ticket_sha256": "f194c38731c80c141862d44acd59bd391dec65c2354873b3d227d20e329735e1", "frozen_at": "2026-12-16T10:10:07.125847+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 440／損益 -2560／PFS 14.7%
- 参照：{"final_receipt_sha256": "d2409c05f6c17fbe1ad2121b25e73b22145856bbdc4149daa11971e1a21bc77b", "result_receipt_sha256": "a5f0aa245c48cfa5f96df41d5caaa8204472d145d9569dac43695ef813e72c19", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "cb0ac88ed113ef3432d61bffcd7c8355e56bc9e1e39c1d53ba282d303760704e", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 10070, "pfs": 95.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T01:23:07.731792+00:00", "source_receipt_sha256": "954c6999d25015db6c4b8fc03bae5b1e2db8680e3615bd2d6cd769dabbf10dd0", "signed_final_at": "2026-12-16T01:23:16.797609+00:00", "delivered_ticket_sha256": "4bda861ea9de73510a1ffd08ef96ce04305d514da9d652cee7725e485991e99e", "settled_ticket_sha256": "d2409c05f6c17fbe1ad2121b25e73b22145856bbdc4149daa11971e1a21bc77b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（スマイルホップ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 1, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 14.7, "profit_loss": -2560, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 14.7, "tickets": 30, "payout": 440} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3c73bc81fa7e475f`／Learning State `0c25b9877ed7`</sub>
