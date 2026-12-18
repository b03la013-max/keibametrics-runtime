# 2026-12-18 KAW_05 詳細反省（自動・実購入なし）

- 公式着順：5-4-3-2-7（上位3頭 [5, 4, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 5／2着 7／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_05.r2", "ticket_sha256": "558c0dd4580292be3122358852d991bbaf7b623d0bb2acd96b015174ef82719d", "frozen_at": "2026-12-18T16:02:53.427816+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 7／2着 8／3着 1；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "9db663feff3ccffde518b341a331b29707caf6018dcd9e31b8586f12c6fc00bb", "result_receipt_sha256": "dd4c96020045e747056f8cce148fb4f559329ecacaffe01488ab3085b98e09ee", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b8f9f276f9915a70eba47f82d66b4328bca4b7046c27c9f9d3c18140027f207a", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T07:36:06.465102+00:00", "source_receipt_sha256": "b37e5b74137d30719cc9167a59f9649c8c597141969d3fc76f0d5ac07002ee42", "signed_final_at": "2026-12-18T07:36:19.317698+00:00", "delivered_ticket_sha256": "d8d721cd2988556ceb88475b0f383736e4c443bec9fad4cd9a44f8e1d1991704", "settled_ticket_sha256": "9db663feff3ccffde518b341a331b29707caf6018dcd9e31b8586f12c6fc00bb"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 7, "TPI-L": 7, "SRI-L": 6, "T3I-L": 9, "HPI-L": 5}, "ruled_neutral_share": 0.027} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ゼルノードゥス）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 7, "second_pre_rank": 8, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 4, 3], "rescues": ["P2_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFIRMED |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 7, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c6e90a323f115ccf`／Learning State `ff36a3e42deb`</sub>
