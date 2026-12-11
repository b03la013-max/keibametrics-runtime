# 2026-12-11 KNZ_04 詳細反省（自動・実購入なし）

- 公式着順：1-5-7-2-6（上位3頭 [1, 5, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 130／損益 -570／PFS 18.6%
- 参照：{"revision": "KNZ_04.r2", "ticket_sha256": "fa49ea31c644b774680ad7ee7a2a56cf79d6f2e553512e21aca5766a99a0cfe9", "frozen_at": "2026-12-11T15:48:32.996314+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1390／損益 -1610／PFS 46.3%
- 参照：{"final_receipt_sha256": "3d00a4c0c22fc1d6d5c777ed58c682595c924e4eeb43a8187125d4e2472d8c03", "result_receipt_sha256": "f730eb9603b9e9f5dda6ba97f520c60e78da0cf158109a69110ea31308fce241", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ae0bfb7ac389626f3c042455a68302e6ace542b648c646cf72c6df18c14ae06e", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1390, "pfs": 15.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T06:49:39.033929+00:00", "source_receipt_sha256": "513d2410d3430121a3d5fc3ad3faaa0afc9b01ec94578d205b9a344f6b2f8156", "signed_final_at": "2026-12-11T06:49:49.396056+00:00", "delivered_ticket_sha256": "99a99bacb1693cbeff2668fdef689182e87dab7241ca85eb7e25b75ec0e8e3f3", "settled_ticket_sha256": "3d00a4c0c22fc1d6d5c777ed58c682595c924e4eeb43a8187125d4e2472d8c03"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 4, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 5, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 46.3, "profit_loss": -1610, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 46.3, "tickets": 30, "payout": 1390} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c79410b34a33c3a0`／Learning State `b793cb8f2c42`</sub>
