# 2026-12-18 KAW_04 詳細反省（自動・実購入なし）

- 公式着順：3-7-5-10-2（上位3頭 [3, 7, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 4／2着 2／3着 6；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "KAW_04.r2", "ticket_sha256": "57c94ccf7696b9d81f402f436fd744b2af0203aa2b27192f36be6781f5a9f9ee", "frozen_at": "2026-12-18T15:39:40.444224+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2960／損益 -3040／PFS 49.3%
- 参照：{"final_receipt_sha256": "2da1a1b0c80f8efd452d901132fa2deece7bb06a24b80e8676eb8f4a639dfae0", "result_receipt_sha256": "9041953413b16c4b0d55e1fee0325887d00041202842ea3544a1bbf75294dd04", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7a668f74736c1cf8f4057e6266617040e8904571982865e495ba5a4c8e6394a7", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2960, "pfs": 22.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-18T06:53:07.933428+00:00", "source_receipt_sha256": "69ac7fe417acae13f0a4384bddea1fd10e402994fc46f7648002f7c9ef30ee80", "signed_final_at": "2026-12-18T06:53:17.893387+00:00", "delivered_ticket_sha256": "9bf4eff2230ea29ec143f4d716b766967cb4a480d98e76622a99eb2cf0576449", "settled_ticket_sha256": "2da1a1b0c80f8efd452d901132fa2deece7bb06a24b80e8676eb8f4a639dfae0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 1, "T3I-L": 1, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 7, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 49.3, "profit_loss": -3040, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 49.3, "tickets": 60, "payout": 2960} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `53e5096951bdf041`／Learning State `7e774ee7cfb3`</sub>
