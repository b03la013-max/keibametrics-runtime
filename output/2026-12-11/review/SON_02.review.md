# 2026-12-11 SON_02 詳細反省（自動・実購入なし）

- 公式着順：4-8-7-6-1（上位3頭 [4, 8, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 5／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 230／損益 -470／PFS 32.9%
- 参照：{"revision": "SON_02.r2", "ticket_sha256": "7d2cb6b9103959d5d0125bff0b4303787db1256aa02b9f0819384e3d558b732c", "frozen_at": "2026-12-11T10:25:16.258214+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 101100／損益 98100／PFS 3370.0%
- 参照：{"final_receipt_sha256": "c4a1b15e774a5dac829c513e56d4027699b10296c90b5e1afc2826de0ba15dcc", "result_receipt_sha256": "654f11e8d544d4dd523c2b993e9c4dc62bb8dd6724600e8bb97f86002f2fd538", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e92585a29b4de7ad9d52aa0621f5469572be22246e88481f31ac30e94ce9a4d8", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 101100, "pfs": 962.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T01:26:46.201471+00:00", "source_receipt_sha256": "8fe3c7866d30ce6c524c995db025703dfb38a0b0d2d5f11a470d05571bdef41c", "signed_final_at": "2026-12-11T01:26:56.516903+00:00", "delivered_ticket_sha256": "c5f653e6df6409e1bbb2e7e014251c71d37f18b418ea3efeeee73d907dcd0876", "settled_ticket_sha256": "c4a1b15e774a5dac829c513e56d4027699b10296c90b5e1afc2826de0ba15dcc"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 8, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 3370.0, "profit_loss": 98100, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1f89cf929c457b2e`／Learning State `99701f980995`</sub>
