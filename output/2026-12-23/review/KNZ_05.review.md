# 2026-12-23 KNZ_05 詳細反省（自動・実購入なし）

- 公式着順：3-1-4-2-6（上位3頭 [3, 1, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 3／2着 6／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 500／返還 200／払戻 0／損益 -500／PFS 0.0%
- 参照：{"revision": "KNZ_05.r2", "ticket_sha256": "bd56cd7a59cb18d13e02842862342963c2a1e39a1ab04b2f1206b2d4a32e1145", "frozen_at": "2026-12-23T13:53:10.003912+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 7／3着 1；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 2000／返還 1000／払戻 0／損益 -2000／PFS 0.0%
- 参照：{"final_receipt_sha256": "0242fa9932948e4cb7403f9d98a10861064a5077e099d37930290f1831b4b955", "result_receipt_sha256": "7c22c31917ef1a09f95f9fa9cb88c837a18b5715b1035c8d07ab0973ac4b09ac", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e771c74c4888b200823c68dbfeb19445ed1f62cc9356f21925bdf03811e7dd03", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 3900, "effective_invest": 9300, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T05:03:59.558893+00:00", "source_receipt_sha256": "7b56493df30347819e7a3f5d6e679542a46de18b483a96395ddb070bd5c4f366", "signed_final_at": "2026-12-23T05:04:08.508162+00:00", "delivered_ticket_sha256": "609bc444d05a47a923ab0a605e7912e18e34ccd85ec40c3c709ca21a9c492ad2", "settled_ticket_sha256": "0242fa9932948e4cb7403f9d98a10861064a5077e099d37930290f1831b4b955"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [9]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 3, "SRI-L": 1, "T3I-L": 4, "HPI-L": 4}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（グスタフ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 2, "second_pre_rank": 7, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 1, 4], "rescues": [], "supports": ["P3_ROLE_CONFIRMED", "ORDERED_PAIR |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -2000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 7} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4834266b6207f06b`／Learning State `f462115a17ce`</sub>
