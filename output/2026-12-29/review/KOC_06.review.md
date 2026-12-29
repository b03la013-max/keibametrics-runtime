# 2026-12-29 KOC_06 詳細反省（自動・実購入なし）

- 公式着順：12-10-3-9-4（上位3頭 [12, 10, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 11／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 130／損益 -570／PFS 18.6%
- 参照：{"revision": "KOC_06.r2", "ticket_sha256": "a78b92b5fc233bd428b15eeb115073d64856d631e9af9d03d2e2efb324e5b695", "frozen_at": "2026-12-29T16:53:19.328111+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 11／3着 2；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 350／損益 -5650／PFS 5.8%
- 参照：{"final_receipt_sha256": "fe914fc4161113c1ff761a8854c098392c5434aca5b52b18c5da9605fff4c6ac", "result_receipt_sha256": "f253a793a31cecf4f6f38f1a63e915abb44ab258669eb1a361ec7c1b7de04d15", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "84fb6821ba518e13fb54a6ea9be25856c73b6f14c5229b6145b7b97006c4c374", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 350, "pfs": 2.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T07:56:22.702068+00:00", "source_receipt_sha256": "301b82feae2fbdf05e7e724ea87ae8f8e2825ee63bc076ecfb5c39bbd4b0c7f9", "signed_final_at": "2026-12-29T07:56:33.486059+00:00", "delivered_ticket_sha256": "072350a486e878f0731ccb4c2de9058688b80bb67ecc6e349667b7899696948c", "settled_ticket_sha256": "fe914fc4161113c1ff761a8854c098392c5434aca5b52b18c5da9605fff4c6ac", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 1, "second_pre_rank": 11, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 10, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROL |
| TICKET | OK | {"head_local_p2": false, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 5.8, "profit_loss": -5650, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 11} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 5.8, "tickets": 60, "payout": 350} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b8fc8a6db7bbba9c`／Learning State `34ad84f6030b`</sub>
