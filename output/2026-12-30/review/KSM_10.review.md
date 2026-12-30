# 2026-12-30 KSM_10 詳細反省（自動・実購入なし）

- 公式着順：5-6-2-8-3（上位3頭 [5, 6, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 3／2着 4／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 510／損益 -190／PFS 72.9%
- 参照：{"revision": "KSM_10.r2", "ticket_sha256": "1f9f1e466d81e843ddd44e172f752bad15859ef47dbadc9ad005b937e2dfb609", "frozen_at": "2026-12-30T14:39:15.752409+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4100／損益 -1900／PFS 68.3%
- 参照：{"final_receipt_sha256": "1cc20acd53ebe9727b998050cb13774bcce2ed27e23f829ebae7823bbacc0ef4", "result_receipt_sha256": "e9d5535e6992f354ef4ef8f187e34631031f6353ba66dd340c380168e330fa7b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "79d20a7a68d19c310ede68fee6ec3eb0d3c1e3605e5bfe90d87dd7f2f82b5bd8", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 4100, "pfs": 39.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T05:50:34.852592+00:00", "source_receipt_sha256": "c09f609c411a4a81693c014ae9bd5d3256621dc8652655aefb274629bd023527", "signed_final_at": "2026-12-30T05:50:42.689994+00:00", "delivered_ticket_sha256": "ba52d3cbd5bbd4646be12c5c8ce7411066fe04a4bd2d4f292d674dcd3d9038a4", "settled_ticket_sha256": "1cc20acd53ebe9727b998050cb13774bcce2ed27e23f829ebae7823bbacc0ef4", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 3, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 6, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 68.3, "profit_loss": -1900, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 68.3, "tickets": 60, "payout": 4100} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `982f8057f7386826`／Learning State `800eff8bc416`</sub>
