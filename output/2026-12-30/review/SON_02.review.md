# 2026-12-30 SON_02 詳細反省（自動・実購入なし）

- 公式着順：5-1-4-3-2（上位3頭 [5, 1, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 5／2着 2／3着 4；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 600／返還 0／払戻 0／損益 -600／PFS 0.0%
- 参照：{"revision": "SON_02.r2", "ticket_sha256": "24e445ec8502210bd751e522ff659bea72ed612becfc7663aa118c6d382a523f", "frozen_at": "2026-12-30T10:33:19.195158+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 2／3着 1；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 960／損益 -5040／PFS 16.0%
- 参照：{"final_receipt_sha256": "d136844c2a67afbfad7956115bc28472f7bfb4830c626d3a9a890b0850ed1db4", "result_receipt_sha256": "09612792a2914dfa4f7b078a4a603748d1936e420020627373744e9ee045a8e7", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "24ef9efaa7228480f6839f7faa476e85d063a7d028415165049c9786d5c91ad8", "signed_final_ticket_count": 48, "signed_final_total_investment": 4800, "signed_final_settlement": {"invest": 4800, "refund": 0, "effective_invest": 4800, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T01:35:22.029249+00:00", "source_receipt_sha256": "4002fe118dcf3e6e365b45e49cbef5ba5e23d3d93da45c51864e5cd638ae0339", "signed_final_at": "2026-12-30T01:35:27.375454+00:00", "delivered_ticket_sha256": "2141422290b2bfe32e3620e7f3c39ff965b05050ec5ce45044c9d4587ddf374c", "settled_ticket_sha256": "d136844c2a67afbfad7956115bc28472f7bfb4830c626d3a9a890b0850ed1db4", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.352} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 2, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 1, 4], "rescues": [], "supports": ["P3_ROLE_CONFIRMED", "ORDERED_PAIR_CONFIRMED"] |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 16.0, "profit_loss": -5040, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": ["HPI-L ranked the winner #1"]} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 16.0, "tickets": 60, "payout": 960} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.352} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `bf090d979c58de61`／Learning State `39c460094db8`</sub>
