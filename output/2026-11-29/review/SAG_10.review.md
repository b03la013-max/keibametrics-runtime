# 2026-11-29 SAG_10 詳細反省（自動・実購入なし）

- 公式着順：4-9-1-2-8（上位3頭 [4, 9, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 5／2着 3／3着 6；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_10.r2", "ticket_sha256": "f66e12b8e6c80f5dba99597f269664ce18304f4924bd7a1ac10d29e98a7cb788", "frozen_at": "2026-11-29T19:25:13.220427+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 2／3着 8；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 820／損益 -5180／PFS 13.7%
- 参照：{"final_receipt_sha256": "97bcee4e764dc0ab3d0abb8c4f5a68bd15932323a78eb2e8d18728ddd9461576", "result_receipt_sha256": "9ec6b066e7fc1cadf5f212ea2e923e3de20cfc4eff8ea89ba7e7616e2bd5fab5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d2f1b96f0a9d7e8469690e52718f9c15a3a68299cfa4d8e03939bca1be07caec", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-11-29T10:29:42.207847+00:00", "source_receipt_sha256": "b4080a59f9202896a5f3940d8568ae40e75c14efbdc22b6d5d7e57fbdca4d1e1", "signed_final_at": "2026-11-29T10:29:55.098837+00:00", "delivered_ticket_sha256": "3ef19b9d5c1129199e1bf77b6bb42b569a51925f91b6fc18b9835b10f909c6c7", "settled_ticket_sha256": "97bcee4e764dc0ab3d0abb8c4f5a68bd15932323a78eb2e8d18728ddd9461576"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 2, "third_pre_rank": 8, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 9, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAIR_CONFIRMED"] |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 13.7, "profit_loss": -5180, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.7, "tickets": 60, "payout": 820} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `9bbfecbca8214cb1`／Learning State `7219c3bae0f9`</sub>
