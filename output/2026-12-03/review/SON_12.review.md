# 2026-12-03 SON_12 詳細反省（自動・実購入なし）

- 公式着順：9-10-1-12-3（上位3頭 [9, 10, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 9；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 620／損益 -80／PFS 88.6%
- 参照：{"revision": "SON_12.r2", "ticket_sha256": "4afa657cc5494f67d0fb9e936e98026a69bb97553d928fbda981cfaf2f68a233", "frozen_at": "2026-12-03T15:46:28.703914+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 9；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1710／損益 -4290／PFS 28.5%
- 参照：{"final_receipt_sha256": "10932e01a100f0974fcd0574328496ea7ce163e5dd46f852acfd039fd3a38b46", "result_receipt_sha256": "bf0b431097d021301f0f41fcf64042612462e23da0b06b9fa96e64eff6e16f1a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2bbcc5868a6576e47a7239f2fbbb998ba3b2b46e60024c88b502f5383c14b2af", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 18160, "pfs": 116.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-03T06:47:55.159253+00:00", "source_receipt_sha256": "249a51c4fc81e83816feae625e19f2523bcbb780acb61900dc37afc2d7c74d24", "signed_final_at": "2026-12-03T06:48:08.046679+00:00", "delivered_ticket_sha256": "4e9e48e8dda8174267594ef6700369eb48db65dac57bcab7866f1c20cb4aff18", "settled_ticket_sha256": "10932e01a100f0974fcd0574328496ea7ce163e5dd46f852acfd039fd3a38b46"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 10, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 28.5, "profit_loss": -4290, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 28.5, "tickets": 60, "payout": 1710} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f0a6c54e8cc16c1d`／Learning State `fc8b07aa4e7e`</sub>
