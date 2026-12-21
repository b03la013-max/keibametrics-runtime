# 2026-12-21 NGY_02 詳細反省（自動・実購入なし）

- 公式着順：8-5-10-11-1（上位3頭 [8, 5, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 8／2着 3／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_02.r2", "ticket_sha256": "e5e91c6afbd23160fbbf6ff49366823793120643a9bd4daa0ac156e3663c1246", "frozen_at": "2026-12-21T14:21:07.419657+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1160／損益 -4840／PFS 19.3%
- 参照：{"final_receipt_sha256": "d891a89cab5e6b2c9e583a08ddb1808b75222be96cbe04cc09d4cf23121bf4bc", "result_receipt_sha256": "296c86add939ba9b76d4a3fcf03d6b888dc3b757131964af18b18e27bfe8d41c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "176e9e20e1f563bb4db5c2e81633bc30b359561d1b485ddbb50552033ab07eba", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 17580, "pfs": 122.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T05:52:08.484521+00:00", "source_receipt_sha256": "e9603de859a5f22537d06644bb7cd9689b61ede9e9f86ec149d0b1f4a49c65cf", "signed_final_at": "2026-12-21T05:52:21.572803+00:00", "delivered_ticket_sha256": "5921eb16bd1d5dfa73e0c12fcf3492acae11d68bf6e77ecd9315a3ba8050dc74", "settled_ticket_sha256": "d891a89cab5e6b2c9e583a08ddb1808b75222be96cbe04cc09d4cf23121bf4bc"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 4, "HPI-L": 7}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ササクレナイ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 5, 10], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAI |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 19.3, "profit_loss": -4840, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 19.3, "tickets": 60, "payout": 1160} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f90e57808e96968c`／Learning State `1635922412df`</sub>
