# 2026-12-20 KOC_11 詳細反省（自動・実購入なし）

- 公式着順：7-4-1-11-8（上位3頭 [7, 4, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 8／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 780／損益 80／PFS 111.4%
- 参照：{"revision": "KOC_11.r2", "ticket_sha256": "22053936485679f1104363aeb5ca6fd47a7b70f77d558da513a618e92f4a76e0", "frozen_at": "2026-12-20T20:12:35.731280+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 12／2着 1／3着 3；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 6000／返還 0／払戻 0／損益 -6000／PFS 0.0%
- 参照：{"final_receipt_sha256": "365f9073e3f09b46a919fe212c08368d8783be5e83a68c677cfd8680c93b03a3", "result_receipt_sha256": "7087e75e8b129425c02ab1731638261555c057e437585afa0592b1129dac3398", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "af039a14b8006d79b80b217877dd65e9848620b54f69121b298173827a0082d6", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 8710, "pfs": 55.8}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T11:41:07.665387+00:00", "source_receipt_sha256": "1ce36dc8e94896a5cb1dadd93e499bbffef0ed84fffd3bba8fdbaccbcfdfc5db", "signed_final_at": "2026-12-20T11:41:22.141036+00:00", "delivered_ticket_sha256": "4709e32a14e3af1d6963dd8c8acf7768725d5a61daac962c5797f5ffb206e1b2", "settled_ticket_sha256": "365f9073e3f09b46a919fe212c08368d8783be5e83a68c677cfd8680c93b03a3"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 12, "TPI-L": 12, "SRI-L": 12, "T3I-L": 12, "HPI-L": 9}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 12, "second_pre_rank": 1, "third_pre_rank": 3, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 4, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -6000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 12, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bddfe6f03e30a9b1`／Learning State `b6d4be4eb89f`</sub>
