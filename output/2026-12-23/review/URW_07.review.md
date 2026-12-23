# 2026-12-23 URW_07 詳細反省（自動・実購入なし）

- 公式着順：4-3-6-8-5（上位3頭 [4, 3, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 4／2着 8／3着 6；W False・P2 False・P3 False
- Top3捕捉 0／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "URW_07.r2", "ticket_sha256": "fa1ead45bad6a9950b032917db8906f8bc0902c20d8fae038ac34a5a89457053", "frozen_at": "2026-12-23T14:42:18.668348+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 7／3着 8；W True・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "0ceb94fbc3b78fa7bdf0ff54272fda2f105873f9fc0a679592987fa9295fff54", "result_receipt_sha256": "5fb08ade9fc2f57fc9a518d2dbcf9a8daa3d0f567994fe4aa7e7a6e94041032c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "af5bd8ccf97495b671012d39106b8ffcb9f4c7adc86457f671b190c0e764f2af", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T05:44:21.175010+00:00", "source_receipt_sha256": "f588cf99de024aeb54686b12e75587370f55aa6ee476704af920c6f59d4ea7ea", "signed_final_at": "2026-12-23T05:44:29.204871+00:00", "delivered_ticket_sha256": "fdd5fbb4503de6bd13f1da69cb2fcc2389f4c901471f2c9bd827cbb7a2710ebc", "settled_ticket_sha256": "0ceb94fbc3b78fa7bdf0ff54272fda2f105873f9fc0a679592987fa9295fff54"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 5, "HPI-L": 3}, "ruled_neutral_share": 0.038} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 2, "second_pre_rank": 7, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 3, 6], "rescues": ["P2_ROLE_RESCUE"], "supports": ["WINNER_ROLE_CONFI |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 7} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `02ec75443ac7c477`／Learning State `24d2cf3f571d`</sub>
