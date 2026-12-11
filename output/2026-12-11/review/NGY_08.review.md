# 2026-12-11 NGY_08 詳細反省（自動・実購入なし）

- 公式着順：1-7-11-2-4（上位3頭 [1, 7, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3

## PAPER

- 1着の事前順位 5／2着 3／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "NGY_08.r2", "ticket_sha256": "7acf3f535818825506f2e0d97f66e770ee28fb91d7c91c2d027b16a76830b05a", "frozen_at": "2026-12-11T15:32:05.991630+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 5／2着 1／3着 12；W False・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "093815f3e6636911128998b22bcf4851b86d2df190f7955fb4612713f4a4e4f7", "result_receipt_sha256": "51e853694de16d595276cf80ea86db5f2143cad4edba37dbce94f35314d02cd3", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7d4b136db171f3614c9c52f0de1c7b875a165811777c6d6bdc9e072abe73aeb5", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 3260, "pfs": 20.9}, "effective_revision": "REVISION_2", "source_at": "2026-12-11T07:06:35.176470+00:00", "source_receipt_sha256": "95b9e1670535149f9efea7ee21e7729ab2b4b62fcdfe472e40c2b6897d55b3b2", "signed_final_at": "2026-12-11T07:06:48.309917+00:00", "delivered_ticket_sha256": "b2161b1c0611b06561f4302c895d178b6aa268a2a18aa504d5587896d8f93691", "settled_ticket_sha256": "093815f3e6636911128998b22bcf4851b86d2df190f7955fb4612713f4a4e4f7"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 12, "HPI-L": 8}, "ruled_neutral_share": 0.075} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 5, "second_pre_rank": 1, "third_pre_rank": 12, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 7, 11], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAI |
| TICKET | ISSUE | {"head_local_p2": null, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": fa |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 5, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fe0b8be43eda71c4`／Learning State `7713c2d82594`</sub>
