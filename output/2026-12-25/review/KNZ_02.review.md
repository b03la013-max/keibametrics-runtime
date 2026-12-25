# 2026-12-25 KNZ_02 詳細反省（自動・実購入なし）

- 公式着順：6-7-4-5-3（上位3頭 [6, 7, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1430／損益 730／PFS 204.3%
- 参照：{"revision": "KNZ_02.r2", "ticket_sha256": "248448c87839a7910ce1873bee7cd02eb87eeb55adbc7894dac6293001a32d66", "frozen_at": "2026-12-25T12:02:07.970544+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 2／3着 3；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1430／損益 -1570／PFS 47.7%
- 参照：{"final_receipt_sha256": "ba6833ee9f253af5a9696ee7d4c40cc130f79e58ac134b3bf731b8a3f5835d27", "result_receipt_sha256": "ad4edf17fa3c24f69f29804f83e66fb3b7d3527fbe2da25fd37b3a3f34d360de", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "60983a3d0f7ee9b7dbb269209403ae9109416ab1d93ab664deb185e942359ca0", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T03:04:16.620376+00:00", "source_receipt_sha256": "f9cb673766a096fe6b812883970cb47ff18f7ddbeaf5c161d07655bb18105933", "signed_final_at": "2026-12-25T03:04:28.567710+00:00", "delivered_ticket_sha256": "6d36c2a720936a1220d567169777e81a6112b6b1cd2bd58f165252f352efca34", "settled_ticket_sha256": "ba6833ee9f253af5a9696ee7d4c40cc130f79e58ac134b3bf731b8a3f5835d27", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 7, "TPI-L": 7, "SRI-L": 7, "T3I-L": 7, "HPI-L": 8}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 7, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": null, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fal |
| CAPITAL | ISSUE | {"pfs": 47.7, "profit_loss": -1570, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P1:HIT_BUT_LOSS | P1 | {"pfs": 47.7, "tickets": 30, "payout": 1430} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bef0deb67a020c58`／Learning State `eaed2004997f`</sub>
