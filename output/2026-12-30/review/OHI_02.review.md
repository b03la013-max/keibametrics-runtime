# 2026-12-30 OHI_02 詳細反省（自動・実購入なし）

- 公式着順：11-10-4-2-8（上位3頭 [11, 10, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 2／2着 5／3着 7；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "OHI_02.r2", "ticket_sha256": "907e31c1b99f9aaaaef3c93550d0682628ad5c0b6a6a03eaf71f42c83ae0cb81", "frozen_at": "2026-12-30T10:52:34.836914+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 7／3着 11；W True・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "3ce8c3a57fac7c282cad5dab6c5dbac6336cface381c3ff4a8138807573db96b", "result_receipt_sha256": "0967c7bcc54e2f88e1ff0f1bde77816af1ccf9157782f01e3d22c175647a62b8", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7487802c4d3727c35cd0feddb512975f74585b26d57ff59b08af9615afbd9bf6", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T01:54:37.539276+00:00", "source_receipt_sha256": "660e1c8437212fd883039188e089ead17842d131c669b60ed7a1fbd8929c7d4a", "signed_final_at": "2026-12-30T01:54:47.961630+00:00", "delivered_ticket_sha256": "b21de12ca56969fbd172dbf6859be386403dfe2e0177c231dd51af54626177ec", "settled_ticket_sha256": "3ce8c3a57fac7c282cad5dab6c5dbac6336cface381c3ff4a8138807573db96b", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 6, "HPI-L": 3}, "ruled_neutral_share": 0.106} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ディアーモルタル）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 3, "second_pre_rank": 7, "third_pre_rank": 11, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 10, 4], "rescues": ["P2_ROLE_RESCUE", "ORDERED_PAIR_RESCUE"], "suppo |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 7} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `034a1556dd7c1649`／Learning State `2f4eed9c23cc`</sub>
