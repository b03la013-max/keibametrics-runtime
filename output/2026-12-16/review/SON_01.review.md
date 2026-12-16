# 2026-12-16 SON_01 詳細反省（自動・実購入なし）

- 公式着順：5-1-8-9-10（上位3頭 [5, 1, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 620／損益 -80／PFS 88.6%
- 参照：{"revision": "SON_01.r2", "ticket_sha256": "5fb10a5b5c94cddb17e8491490ed9df0b1c331ad8c278d95657b08d62a94f553", "frozen_at": "2026-12-16T09:55:20.246504+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 2180／損益 -820／PFS 72.7%
- 参照：{"final_receipt_sha256": "6b7e82d1be0de2b999e14f679ce180c9fb3c94474e59b1a9edf87839f5618a79", "result_receipt_sha256": "0da1e5672d5bd7ee50b8d15ed53d6b5cd8ac5c103c683b031d1f667249cb94a6", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "00eaf9d5f450a6a70a04b4e887e8f33dd416f8a9f63b78127e0fb86c6d638169", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2180, "pfs": 16.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T00:58:38.871233+00:00", "source_receipt_sha256": "2138fd061c3447c2c94f5fe6ba92655da799fa6f07ebd1a5394bbc1468d51b0c", "signed_final_at": "2026-12-16T00:58:51.969218+00:00", "delivered_ticket_sha256": "640bdf0f3ce911109398d473f745da1d730ef8e06fa9221937b24f2474187ffb", "settled_ticket_sha256": "6b7e82d1be0de2b999e14f679ce180c9fb3c94474e59b1a9edf87839f5618a79"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 1, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 72.7, "profit_loss": -820, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 72.7, "tickets": 30, "payout": 2180} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5fc0f9fe0a46c959`／Learning State `f813d719c1d5`</sub>
