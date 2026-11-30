# 2026-11-30 OHI_01 詳細反省（自動・実購入なし）

- 公式着順：8-11-4-6-1（上位3頭 [8, 11, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 900／返還 0／払戻 7010／損益 6110／PFS 778.9%
- 参照：{"revision": "OHI_01.r2", "ticket_sha256": "f5e0d5ee89c6c521f633b7a3cd2e0fd16a7e0ae7427a8db4b1fb0322ab6c3a4f", "frozen_at": "2026-11-30T13:35:02.022640+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 14；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2020／損益 -3980／PFS 33.7%
- 参照：{"final_receipt_sha256": "99cdabc0ba9b79b0c9518d5c0aec15f6ce3fadb2488afbe2acba5864dbfebcd8", "result_receipt_sha256": "f31660f95facf0df02af1cbf16e7a3d1800213a5d0137e8a23c39c7f2b2a8879", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f0d9b6bdc3485bea085c70fbbe0901d7fac80ffd63d5dbdcf11bfc34b18de93b", "signed_final_ticket_count": 192, "signed_final_total_investment": 19200, "signed_final_settlement": {"invest": 19200, "refund": 0, "effective_invest": 19200, "payout": 8650, "pfs": 45.1}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T05:10:17.019972+00:00", "source_receipt_sha256": "3ab26d03845655831dfbc5fbb7e7276e9a5a1b1a4ea99e4bc30c3c358ddc3ae2", "signed_final_at": "2026-11-30T05:10:31.518672+00:00", "delivered_ticket_sha256": "c371c119cb300783bdf0c43f810acf96da66dbfdaedbfcccdcd2702b413ea7c7", "settled_ticket_sha256": "99cdabc0ba9b79b0c9518d5c0aec15f6ce3fadb2488afbe2acba5864dbfebcd8"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 14, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 11, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 33.7, "profit_loss": -3980, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 33.7, "tickets": 60, "payout": 2020} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `177423f358c9550a`／Learning State `e5a9c589e60f`</sub>
