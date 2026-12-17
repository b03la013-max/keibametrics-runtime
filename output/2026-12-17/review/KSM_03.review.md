# 2026-12-17 KSM_03 詳細反省（自動・実購入なし）

- 公式着順：8-7-1-4-3（上位3頭 [8, 7, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 4／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 380／損益 -1220／PFS 23.8%
- 参照：{"revision": "KSM_03.r2", "ticket_sha256": "f6544ac5be122e8e8f396bb72483eb88517af7dc93d6afda9adfdb07d1c954e9", "frozen_at": "2026-12-17T11:34:08.344086+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 6080／損益 3080／PFS 202.7%
- 参照：{"final_receipt_sha256": "38e1eb718528bdb9880f8b187f279ef124724541eaf0e15d1fe46f14cb003f72", "result_receipt_sha256": "8af7aa5dbb8c20bd7f36f2de39a2cf85b4969c5f39e5ade1147e6ac4c391435f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "174d9ff5e6bba13c28c5f910fc8eb3a5831ac028e63d6eceb09ff6c7feaa72c7", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 6080, "pfs": 57.9}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T02:48:31.900981+00:00", "source_receipt_sha256": "2981d01377a8947d6cecf22f8ebba47a2287596049ef6b0de94e6c74f90dbef0", "signed_final_at": "2026-12-17T02:48:43.734998+00:00", "delivered_ticket_sha256": "5c58535ca77151332af434f0d367d4a5d65a0c4b0be2a39c906f91b79ac8a628", "settled_ticket_sha256": "38e1eb718528bdb9880f8b187f279ef124724541eaf0e15d1fe46f14cb003f72"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 7, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 202.7, "profit_loss": 3080, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `47a8a15e8d04d673`／Learning State `dbe5212862b6`</sub>
