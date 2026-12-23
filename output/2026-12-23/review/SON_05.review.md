# 2026-12-23 SON_05 詳細反省（自動・実購入なし）

- 公式着順：2-9-11-3-6（上位3頭 [2, 9, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 810／損益 -790／PFS 50.6%
- 参照：{"revision": "SON_05.r2", "ticket_sha256": "2a9d47ef874d9712c0c314c358740eefd3a42a3d43e5c37043a96f0d762a1e76", "frozen_at": "2026-12-23T12:02:19.575023+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 630／損益 -2370／PFS 21.0%
- 参照：{"final_receipt_sha256": "ecf181bb19c455c2c2440935aac2b9fe6beed86dc1e534dabe6458173bf983ce", "result_receipt_sha256": "2dc9b6ddc9a17fddddb08591321e7b0b28a2d7e6291c9ccbf7a5b0092c712613", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6a692d5fa4dc391f166c31470741d92d7040edbb79f07ed9f1fc65a383b78e89", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 630, "pfs": 4.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T03:04:23.603218+00:00", "source_receipt_sha256": "efdb796b4d291b67b62fa723b6dee32c2f3f40d848ffbb26bc7ffced45064909", "signed_final_at": "2026-12-23T03:04:34.125347+00:00", "delivered_ticket_sha256": "21d0d40046bdd2ab656c20c4cf1482acd0cfc075d4fc6c0cb2c0974cd2620b58", "settled_ticket_sha256": "ecf181bb19c455c2c2440935aac2b9fe6beed86dc1e534dabe6458173bf983ce"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.034} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 9, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 21.0, "profit_loss": -2370, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 21.0, "tickets": 30, "payout": 630} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f14586dde7c1222d`／Learning State `578b63c6b86e`</sub>
