# 2026-12-17 SON_05 詳細反省（自動・実購入なし）

- 公式着順：7-3-12-10-2（上位3頭 [7, 3, 12]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 12；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 1600／返還 0／払戻 0／損益 -1600／PFS 0.0%
- 参照：{"revision": "SON_05.r2", "ticket_sha256": "4546376de034f22974ab1889654749827911f4b55992cb0ac7f249aae871b39b", "frozen_at": "2026-12-17T12:02:32.989687+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 11；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 2380／損益 -620／PFS 79.3%
- 参照：{"final_receipt_sha256": "0e707bc0588a3e7999bac10bdb580b4ed135efb350b726e6bbce90527dd79b9e", "result_receipt_sha256": "e965ffbf9f300fb926a09827f9c06ce0c4239cbf9be3a8e803654f13e1d60cf8", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "af4d29174021ebb8432a0f819b0d02f7b8ea1b35f11ef7eaff49b287b75d7d34", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 6670, "pfs": 42.8}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T03:34:29.466740+00:00", "source_receipt_sha256": "0ebaa372d54f81a13d3d19d83f0f8a7c490a61bee96bc40c41b44dae2892a90e", "signed_final_at": "2026-12-17T03:34:43.855008+00:00", "delivered_ticket_sha256": "de5800f0d867616d31acb5cf300d6b65b3f22fe99c16d9569dd148027f8af45b", "settled_ticket_sha256": "0e707bc0588a3e7999bac10bdb580b4ed135efb350b726e6bbce90527dd79b9e"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 11, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 3, 12], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 79.3, "profit_loss": -620, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 79.3, "tickets": 30, "payout": 2380} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `01e76e7ce3a0f480`／Learning State `513c3a92706f`</sub>
