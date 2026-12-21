# 2026-12-21 SAG_02 詳細反省（自動・実購入なし）

- 公式着順：10-2-8-4-9（上位3頭 [10, 2, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 260／損益 -440／PFS 37.1%
- 参照：{"revision": "SAG_02.r2", "ticket_sha256": "f0240fc0a20738f86ae146e46de1cf3827bdac2adc52a9ae4a5b6de519689773", "frozen_at": "2026-12-21T14:34:05.828340+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5480／損益 -520／PFS 91.3%
- 参照：{"final_receipt_sha256": "f04f48e35ff6267aa94f7b0b594838354d9cdbabfa730f99e1998ec9f35f9890", "result_receipt_sha256": "db0beb4cae6d077f6a92f13db82e2293242555bdb42ba404deb831e20d0b4051", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "283e469c2dfbeec87c62f3e2be770b2006b514fa429613e7e4634df153eeaa5f", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 5480, "pfs": 41.5}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T06:07:54.385089+00:00", "source_receipt_sha256": "bc2a13878067e2b920a9cf42edb5603bb594815b9fa9c79627ed41f8cc972b72", "signed_final_at": "2026-12-21T06:08:08.391268+00:00", "delivered_ticket_sha256": "d8300d3cb6c5c2a15cd5026d5f53cc6e32ab0f6ae66c22fc6a7b57f952be5f9f", "settled_ticket_sha256": "f04f48e35ff6267aa94f7b0b594838354d9cdbabfa730f99e1998ec9f35f9890"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 3, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ラッキーリップス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 2, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 91.3, "profit_loss": -520, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 91.3, "tickets": 60, "payout": 5480} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a076f8d3a904f2ba`／Learning State `5db12064035c`</sub>
