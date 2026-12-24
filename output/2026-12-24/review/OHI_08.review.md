# 2026-12-24 OHI_08 詳細反省（自動・実購入なし）

- 公式着順：1-3-4-11-7（上位3頭 [1, 3, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 11；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 120／損益 -580／PFS 17.1%
- 参照：{"revision": "OHI_08.r2", "ticket_sha256": "190fd693527d455cff58195ee7cde707a6f779ed4aabf022902a46324f3deb0a", "frozen_at": "2026-12-24T18:16:07.142975+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 270／損益 -2730／PFS 9.0%
- 参照：{"final_receipt_sha256": "735a4b8525c63a6dc48ced63263053503f453ef092059b6bbc6ef914f7bb5590", "result_receipt_sha256": "4610dde1f820216563292fefae11629fa3c9bdd2e72e39c8ab33343c004fe519", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a6274a693f0b98b5824277f8468e224caae921e855e8abbe4c8833b59a985a3d", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 3010, "pfs": 16.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T09:25:56.333349+00:00", "source_receipt_sha256": "66b4b2362055fbe7a5120ec609dff9ea56aee2502eb963e31f2f7665b1d7cfd6", "signed_final_at": "2026-12-24T09:26:11.798443+00:00", "delivered_ticket_sha256": "752a7aa6604de524c2c55be36bf070b2408db7a22660e1b38fd38c112e10dd00", "settled_ticket_sha256": "735a4b8525c63a6dc48ced63263053503f453ef092059b6bbc6ef914f7bb5590", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 13, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 3, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 9.0, "profit_loss": -2730, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 9.0, "tickets": 30, "payout": 270} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `218e2c28d096194a`／Learning State `8ba2eaae727d`</sub>
