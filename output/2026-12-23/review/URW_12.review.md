# 2026-12-23 URW_12 詳細反省（自動・実購入なし）

- 公式着順：4-8-9-11-6（上位3頭 [4, 8, 9]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 2／3着 10；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "URW_12.r2", "ticket_sha256": "ce66c4d0abd17d4132490b8fb3146d588710cf8f835e5b27275ce16152f7ae87", "frozen_at": "2026-12-23T17:38:20.130282+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 820／損益 -2180／PFS 27.3%
- 参照：{"final_receipt_sha256": "d293b959f0bf124f68ab67a7319a7d90a8357af027ab485e6ca34a3d70f1ed9c", "result_receipt_sha256": "6dd8ecdf18b1e617a1e46a830d9fb690326a5975ed9fa9822a8d3e3dec06f735", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "856c4f2769a22dcb28d52d7761c0fb82b28e40ffeb6d37a6b1a10e174ac39181", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 9290, "pfs": 59.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T08:40:24.637305+00:00", "source_receipt_sha256": "3132d73261c87a5eb403e6e0c1e74c1c5907f622f3618329dc4c2f060759ee13", "signed_final_at": "2026-12-23T08:40:33.457068+00:00", "delivered_ticket_sha256": "1bf2528b9e1e8a6c8a26963fe0c82c65775be0e2e8f2ffc8b43018e9613146f9", "settled_ticket_sha256": "d293b959f0bf124f68ab67a7319a7d90a8357af027ab485e6ca34a3d70f1ed9c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.037} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 8, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 27.3, "profit_loss": -2180, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 27.3, "tickets": 30, "payout": 820} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `08ccfe9a873d06e0`／Learning State `cd8050a3235f`</sub>
