# 2026-12-18 KAW_03 詳細反省（自動・実購入なし）

- 公式着順：6-1-2-7-9（上位3頭 [6, 1, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 3／2着 4／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 0／払戻 3740／損益 2940／PFS 467.5%
- 参照：{"revision": "KAW_03.r2", "ticket_sha256": "c153b0b65a2f9d198dad9db644e042145c18920c19743e52d239fe6714bb63da", "frozen_at": "2026-12-18T15:08:28.763688+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 8／3着 1；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "72dd11a83542bbd716a5993abf226cd53f63e11e0a7bd269ee034d7bfd72f82b", "result_receipt_sha256": "053caaad84bce760ac6af994b64af33a1f136d792225483d56c5e5ade4a97cf5", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "321b3cdd1ff75404a62c9bc0d751a98e5e6cfd4920bba1821ac61524f09956a4", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-18T06:38:22.076022+00:00", "source_receipt_sha256": "d4b2f46b4d52aeb00a1b70b03b89fbb18d5be141695c917fd362b2aa35e2ae90", "signed_final_at": "2026-12-18T06:38:34.034231+00:00", "delivered_ticket_sha256": "594f83be562548cfe5172d4b5ce496d667c9f10d52ac92bb50d5b7107d799f32", "settled_ticket_sha256": "72dd11a83542bbd716a5993abf226cd53f63e11e0a7bd269ee034d7bfd72f82b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 3, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 8, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 1, 2], "rescues": ["WINNER_ROLE_RESCUE", "P2_ROLE_RESCUE", "ORDERED_P |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": ["HPI-L ranked the winner #1"]} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f1307f0028b21153`／Learning State `127d8951a6b6`</sub>
