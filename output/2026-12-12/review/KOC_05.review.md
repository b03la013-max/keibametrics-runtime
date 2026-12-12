# 2026-12-12 KOC_05 詳細反省（自動・実購入なし）

- 公式着順：9-5-10-2-8（上位3頭 [9, 5, 10]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3

## PAPER

- 1着の事前順位 5／2着 9／3着 4；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "KOC_05.r2", "ticket_sha256": "a06a2144ddce216839c1edca1718babb437068dbfda58e879e421cc83340c3b6", "frozen_at": "2026-12-12T16:27:01.280804+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 6／2着 11／3着 2；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "5868a6e80fb14ce6e2f1e58c1da0372d478fb7635b840a03b770c0c0d427e8a0", "result_receipt_sha256": "77bbbc37f4edae803b836e92407d2a16fb6c74c0209007c675026c249adcac68", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5f9a6e6e76d27f0768f56c98cc2ac4208fb6c9ae4bb8b51fe0756229c7fe3658", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 126730, "pfs": 880.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-12T07:30:20.103051+00:00", "source_receipt_sha256": "24bb942b079abd8573c2171f1b024a528f37425a89199fd96d485290cfad75d7", "signed_final_at": "2026-12-12T07:30:33.429167+00:00", "delivered_ticket_sha256": "5a101de71ada60a65e7dd25c656c48e66f42a838396901a34f4c656cea958c7a", "settled_ticket_sha256": "5868a6e80fb14ce6e2f1e58c1da0372d478fb7635b840a03b770c0c0d427e8a0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 6, "T3I-L": 3, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（インユアアイズ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 6, "second_pre_rank": 11, "third_pre_rank": 2, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 5, 10], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [ |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 6, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b605d34bbc669984`／Learning State `4646af215fda`</sub>
