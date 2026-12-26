# 2026-12-26 MIZ_02 詳細反省（自動・実購入なし）

- 公式着順：9-6-10-8-3（上位3頭 [9, 6, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1140／損益 440／PFS 162.9%
- 参照：{"revision": "MIZ_02.r2", "ticket_sha256": "fdfcfb1a482d345d8d33ee3543bab740361cb623e3d918d0e25e223779459a56", "frozen_at": "2026-12-26T10:32:21.902986+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 580／損益 -5420／PFS 9.7%
- 参照：{"final_receipt_sha256": "35a4f3d648cf3ca49afadfd5e224dd690d92a704f7923c1ba2c4b1af780e4b2c", "result_receipt_sha256": "bcedf119963e9fb8e882406adb4264aa7c76a32088076ebdf86c584a1a030b16", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4646b39405d87059ee593325195c26bd9ffec5e396340d12f3679ead1d162d8e", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 4340, "pfs": 36.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T01:34:46.475226+00:00", "source_receipt_sha256": "fcedf04ec92aa2b13447882604780a45e909c1a49d8dcec78c89f13e573bfeb6", "signed_final_at": "2026-12-26T01:34:59.240618+00:00", "delivered_ticket_sha256": "f6150ac1ccbe681a3865f7fc14ce402e379798530e0991c50d8e41b8cfed3e5e", "settled_ticket_sha256": "35a4f3d648cf3ca49afadfd5e224dd690d92a704f7923c1ba2c4b1af780e4b2c", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [5]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 6, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 9.7, "profit_loss": -5420, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 9.7, "tickets": 60, "payout": 580} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5de1b8ce31bd4ac6`／Learning State `d334c51310dd`</sub>
