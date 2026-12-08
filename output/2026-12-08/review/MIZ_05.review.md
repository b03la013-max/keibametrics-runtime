# 2026-12-08 MIZ_05 詳細反省（自動・実購入なし）

- 公式着順：10-4-9-2-3（上位3頭 [10, 4, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 10／2着 5／3着 6；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 0；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_05.r2", "ticket_sha256": "be24239ef88de78e8651b8062c99156da47b59165cd3d8951efc1b05c6323af4", "frozen_at": "2026-12-08T12:07:16.248382+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 12／2着 1／3着 10；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "516745be1eb2d55b4b601b6fbfe7d8bbdb68f65b7a0d97fb5e626d21c1ac583c", "result_receipt_sha256": "2ea565af848f4de0f4f63f5b8d7ee553f3dcabd737f255b222bf0430a3993f67", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a8888ff5953f7350b0921f4a4720c0115c8d6865534a55c00d9466a2384fe8ef", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T03:09:33.260955+00:00", "source_receipt_sha256": "7d7436933c4a80510c600312a06f13bbeadfde11f06f77f22b4274f958f6f01d", "signed_final_at": "2026-12-08T03:09:47.010228+00:00", "delivered_ticket_sha256": "441cb96bfc22f446f01e977f2495d4f58f265c232abbf766be758af447577396", "settled_ticket_sha256": "516745be1eb2d55b4b601b6fbfe7d8bbdb68f65b7a0d97fb5e626d21c1ac583c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 11, "TPI-L": 11, "SRI-L": 12, "T3I-L": 11, "HPI-L": 9}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 12, "second_pre_rank": 1, "third_pre_rank": 10, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 4, 9], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 12, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `18ac8048811feb95`／Learning State `dc75f2d71bbd`</sub>
