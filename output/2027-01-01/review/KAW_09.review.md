# 2027-01-01 KAW_09 詳細反省（自動・実購入なし）

- 公式着順：7-4-1-6-11（上位3頭 [7, 4, 1]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 6／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 900／返還 0／払戻 1060／損益 160／PFS 117.8%
- 参照：{"revision": "KAW_09.r2", "ticket_sha256": "d81d4921d8d2ebd9bf6e250c811897d88b04a1b13371b6b4adb07e12afd4d751", "frozen_at": "2027-01-01T14:42:22.072910+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2890／損益 -3110／PFS 48.2%
- 参照：{"final_receipt_sha256": "04e8b7ad1077b58cbf4ceed1797eb290e33d50df602f8776df5c18df8ebfecca", "result_receipt_sha256": "fbb4803b64dcf0a3b5cd466e40716b7cc05e2d48c2ebde2f8249e85dcfb083f2", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "aaa1b2a180b860095afe85d289679ee9ac32f7f31e23be90e3bf4625588788de", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2890, "pfs": 20.1}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T05:44:24.487761+00:00", "source_receipt_sha256": "5ca13cd0b1357aa313e0effebeaceb904ed440729ebc5fa4ccb5fdb979601911", "signed_final_at": "2027-01-01T05:44:34.358838+00:00", "delivered_ticket_sha256": "d6cfecd97e6999bb2dae84017388a5f84427c250354b9d6b570e7569623e2f45", "settled_ticket_sha256": "04e8b7ad1077b58cbf4ceed1797eb290e33d50df602f8776df5c18df8ebfecca", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 4, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 48.2, "profit_loss": -3110, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 48.2, "tickets": 60, "payout": 2890} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `16cd652ae21270ae`／Learning State `075184773114`</sub>
