# 2026-12-20 MIZ_08 詳細反省（自動・実購入なし）

- 公式着順：4-6-9-10-8（上位3頭 [4, 6, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 5；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_08.r2", "ticket_sha256": "396dc0484355ab172b781b52c6b72a3108bad75fbc1a9e3660c036266f496103", "frozen_at": "2026-12-20T14:10:11.065156+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 8；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1410／損益 -4590／PFS 23.5%
- 参照：{"final_receipt_sha256": "e3e95479e0849795025bf51e63a38645875acf15f1dd99527accfaf0f386d2e9", "result_receipt_sha256": "c6a04b7ec570dc8efb81fdc93c09066c1ce918cf8d3bb13d807689483e429c09", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "51786545556cb8262c8595d7fd40af38df447f59403c1061d959717bb162963c", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 9850, "pfs": 63.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T05:42:08.721440+00:00", "source_receipt_sha256": "f82ec26b1535e86b36e8b0788d1d62d1646c403950c088c32576a53864838785", "signed_final_at": "2026-12-20T05:42:24.429943+00:00", "delivered_ticket_sha256": "01cb9a9a93cbf74d33e97ddbae4babc828705b40284f23586605953567038471", "settled_ticket_sha256": "e3e95479e0849795025bf51e63a38645875acf15f1dd99527accfaf0f386d2e9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 6, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 23.5, "profit_loss": -4590, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 23.5, "tickets": 60, "payout": 1410} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `529606fb41919680`／Learning State `6268723efa85`</sub>
