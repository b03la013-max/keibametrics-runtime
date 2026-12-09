# 2026-12-09 NGY_11 詳細反省（自動・実購入なし）

- 公式着順：6-1-5-2-10（上位3頭 [6, 1, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 12；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 350／損益 -350／PFS 50.0%
- 参照：{"revision": "NGY_11.r2", "ticket_sha256": "3459126029620c9600977646d18aa949e453f103534748f1a3289065d2d328be", "frozen_at": "2026-12-09T19:05:42.070260+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 12；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1230／損益 -4770／PFS 20.5%
- 参照：{"final_receipt_sha256": "be9743938d0bbaa4a84e4717aa03f3e2ead950fbfa52cebef73dd9054e064891", "result_receipt_sha256": "cfe128b15b75fbc486d80bcda0a2a4205cb237dc8cbb199042d7f1bda257ee9f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "55c77c95d2ceeeab3ea1d9cd67be7b64a6a1ace7609240940f2cd909ea411b0c", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 26850, "pfs": 172.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-09T10:07:13.767259+00:00", "source_receipt_sha256": "3d0a10ae60acc44a81a93a1e71495f10725faabadc5d1c7770e86ede2b73bc52", "signed_final_at": "2026-12-09T10:07:27.638289+00:00", "delivered_ticket_sha256": "35b2564853f44f98aff57232505f86e7c7f0bf3c0021947726dd59f48e8e5ec1", "settled_ticket_sha256": "be9743938d0bbaa4a84e4717aa03f3e2ead950fbfa52cebef73dd9054e064891"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 4, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ヒフミバンダム）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 12, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 1, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 20.5, "profit_loss": -4770, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 20.5, "tickets": 60, "payout": 1230} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `75b11bd24d0c900a`／Learning State `d953a38f60fe`</sub>
