# 2026-12-26 KOC_07 詳細反省（自動・実購入なし）

- 公式着順：8-6-3-1-9（上位3頭 [8, 6, 3]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 320／損益 -380／PFS 45.7%
- 参照：{"revision": "KOC_07.r2", "ticket_sha256": "b6dcfa79d10363f93fe89553ba05ee2a0ba146c252efef2f812036bc8860dda8", "frozen_at": "2026-12-26T17:37:07.370462+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 820／損益 -5180／PFS 13.7%
- 参照：{"final_receipt_sha256": "294bba4dcbcfc42d520b50090f44d1a78a79231e6648c7e43da27e97013a129b", "result_receipt_sha256": "0b140359e1b9e1db77788446ae0345bea6e1aa449d482959b8a85a21148e02b9", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9a2e8ffaad9852a2ad55dd5b2e5ef1b8e1dfbdc006deece19770827038afec5d", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 820, "pfs": 6.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T08:47:39.207680+00:00", "source_receipt_sha256": "e2efe272dd14b97e0eb1d51d957290495cc14c1066748364706aa2768aa579a8", "signed_final_at": "2026-12-26T08:47:51.544963+00:00", "delivered_ticket_sha256": "952274e8428c38b66e51e9dc8d862d46515bf28bc1073613e64145cc8b43b1e6", "settled_ticket_sha256": "294bba4dcbcfc42d520b50090f44d1a78a79231e6648c7e43da27e97013a129b", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 6, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 13.7, "profit_loss": -5180, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.7, "tickets": 60, "payout": 820} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1c7ac86674799b74`／Learning State `6a7b5c22ddb8`</sub>
