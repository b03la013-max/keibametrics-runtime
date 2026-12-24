# 2026-12-24 URW_02 詳細反省（自動・実購入なし）

- 公式着順：10-2-1-8-9（上位3頭 [10, 2, 1]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 2／3着 9；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "URW_02.r2", "ticket_sha256": "77c44206729ebfd327b3c71ce4d27388370d2d1de1165df4023d1a5eb3f98dd7", "frozen_at": "2026-12-24T12:03:24.745325+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 2020／損益 -980／PFS 67.3%
- 参照：{"final_receipt_sha256": "d70d8aa922b8be35f87a8a375df52d015202ebd1765701cb0891f556e793b1cd", "result_receipt_sha256": "c56ebd06f6dcae730b63e1b70a8c75751efd1c2779856d54274bb5938c9a5b8e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7dadb779fc1f96cb6e4064bb413eb6a1b6f10c2ef26ee1d8b2bb805beb98724d", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 16160, "pfs": 103.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T03:04:02.211578+00:00", "source_receipt_sha256": "0b19e4f382f54ae7f3d337cea5e52dc2eb5cf0791e1f8315716924c795ecc0cc", "signed_final_at": "2026-12-24T03:04:16.011814+00:00", "delivered_ticket_sha256": "2a60bb68b277baa34a3fc305284c34186f2b158bbd0a7e032f69dd146a0c70d4", "settled_ticket_sha256": "d70d8aa922b8be35f87a8a375df52d015202ebd1765701cb0891f556e793b1cd", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 2, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 67.3, "profit_loss": -980, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 67.3, "tickets": 30, "payout": 2020} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `02c6d76067591ba3`／Learning State `8f2f4c58c2fa`</sub>
