# 2026-12-24 URW_07 詳細反省（自動・実購入なし）

- 公式着順：6-8-4-9-1（上位3頭 [6, 8, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 1／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1040／損益 340／PFS 148.6%
- 参照：{"revision": "URW_07.r2", "ticket_sha256": "e08a0f785e46764214f0281d1acc4be62e2baa7cb17308f53249d7b82dd3d647", "frozen_at": "2026-12-24T14:32:22.574646+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 5990／損益 2990／PFS 199.7%
- 参照：{"final_receipt_sha256": "856b2364bc65c0433376d5b6f972d2b0df3ea1b020aaa0db35c2480163e4cc32", "result_receipt_sha256": "f1152623dca51062828ed654ebb9e6adbd6b144edf21476083bc7d82749e737a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "36900f2c00780a0855775fe21b0e80a0a0f23700401b4d25014aa04c800f65ad", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 5990, "pfs": 41.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T05:34:31.356061+00:00", "source_receipt_sha256": "ea898a34e4a842a170f2dc35f7446e4d7f8041445aa8017f5216a22914d3804a", "signed_final_at": "2026-12-24T05:34:45.143151+00:00", "delivered_ticket_sha256": "7082697e0cca55e2e4582052a434a543b0de999abf405dadf181a027d946514d", "settled_ticket_sha256": "856b2364bc65c0433376d5b6f972d2b0df3ea1b020aaa0db35c2480163e4cc32", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 3}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 8, 4], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 199.7, "profit_loss": 2990, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3c8e6fa6f6d3d634`／Learning State `31b2ca6301d5`</sub>
