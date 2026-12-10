# 2026-12-10 FNB_09 詳細反省（自動・実購入なし）

- 公式着順：2-12-8-7-10（上位3頭 [2, 12, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 10；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "FNB_09.r2", "ticket_sha256": "50ad60c07d11b567077099488a8e522675042de8d2afc9b5772ad37b756f29c6", "frozen_at": "2026-12-10T18:10:45.003810+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 13；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1720／損益 -1280／PFS 57.3%
- 参照：{"final_receipt_sha256": "f1900e750f4cfd590680eeca289baa8cf18f234df47c6fb5d5cb365a990230ed", "result_receipt_sha256": "4f6ae9a7911bb73d8fcb4f364bdaa74d81bfa319c81b78fd53c525da3568bba1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2a350e5143969b890440da31b79f179f01d7b68b50c5a6106fe56331ac6095ef", "signed_final_ticket_count": 168, "signed_final_total_investment": 16800, "signed_final_settlement": {"invest": 16800, "refund": 0, "effective_invest": 16800, "payout": 3270, "pfs": 19.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T09:12:15.262970+00:00", "source_receipt_sha256": "56f8f157770f1704e3cbed3d4710743ff4dd9336c05b53832a6bf0d2f4420f5f", "signed_final_at": "2026-12-10T09:12:29.767825+00:00", "delivered_ticket_sha256": "c0e30a98737000783590cbd88b85f3a87123a6bc9e5ad64908e20392e9e783e1", "settled_ticket_sha256": "f1900e750f4cfd590680eeca289baa8cf18f234df47c6fb5d5cb365a990230ed"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 13, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 12, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 57.3, "profit_loss": -1280, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 57.3, "tickets": 30, "payout": 1720} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fd4ffc1629292189`／Learning State `cbd75abcf1ce`</sub>
