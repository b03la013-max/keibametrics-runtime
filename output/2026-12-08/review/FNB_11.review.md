# 2026-12-08 FNB_11 詳細反省（自動・実購入なし）

- 公式着順：10-12-9-3-11（上位3頭 [10, 12, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 7；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 790／損益 90／PFS 112.9%
- 参照：{"revision": "FNB_11.r2", "ticket_sha256": "2443d7cc624fd29ce236b7a5567962c048d38e33da7d53065964d509df23099d", "frozen_at": "2026-12-08T19:20:01.330628+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1590／損益 -4410／PFS 26.5%
- 参照：{"final_receipt_sha256": "d136d3d493e8dc462955572e68972df65534f46de7fdd05ca7e5c741a7f020f6", "result_receipt_sha256": "5c0852825d21eec9204cac79ab64e8112debb267508852d8edbbf9668bee0ecd", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "282d1ba2c04eb03ef07e7c27b5ad6d5a05e03b7bcf6bbf92d19d2b94906d44d1", "signed_final_ticket_count": 180, "signed_final_total_investment": 18000, "signed_final_settlement": {"invest": 18000, "refund": 0, "effective_invest": 18000, "payout": 1590, "pfs": 8.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T10:23:17.345164+00:00", "source_receipt_sha256": "b23c7d01a8bf0ea03ce3307c410c3ab30fc8d04352395fd3a273a02520d8dce5", "signed_final_at": "2026-12-08T10:23:31.794700+00:00", "delivered_ticket_sha256": "8103cf9939b54e5b146c7f4361b24194aa147112ac0ad517417fab3031891507", "settled_ticket_sha256": "d136d3d493e8dc462955572e68972df65534f46de7fdd05ca7e5c741a7f020f6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 12, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 26.5, "profit_loss": -4410, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 26.5, "tickets": 60, "payout": 1590} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `246f4fa90305641a`／Learning State `ec1fa22ff305`</sub>
