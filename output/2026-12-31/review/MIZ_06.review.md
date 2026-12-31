# 2026-12-31 MIZ_06 詳細反省（自動・実購入なし）

- 公式着順：10-2-6-8-7（上位3頭 [10, 2, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 7／3着 3；W False・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "MIZ_06.r2", "ticket_sha256": "ca144c563daa8ff1b9b95951601a22c53bca3a9224e3334782d3086b2dc010fe", "frozen_at": "2026-12-31T12:48:19.095955+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 6／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 23000／損益 17000／PFS 383.3%
- 参照：{"final_receipt_sha256": "d4aafcb18adfe42bf1f1426658c6ff00fe1b6f010c672fd876bd8cae3224095e", "result_receipt_sha256": "7ef2de076fb97c03924f3ba14b477e4846d6cb3615b437928bf103cf35c359c1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "11edb37af8f18a688c84e711b63371a2ddfa367501f29481e7bc38a39a013fde", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 18840, "pfs": 142.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-31T03:50:22.974997+00:00", "source_receipt_sha256": "390468bef30dcf21384c299ab34979234879a8f5a07ba2c3ba0a63ca153815d3", "signed_final_at": "2026-12-31T03:50:30.932626+00:00", "delivered_ticket_sha256": "903d5b89a2deb59c7de868140cd0172f55016d4c424107c901c392bb0ff0705e", "settled_ticket_sha256": "d4aafcb18adfe42bf1f1426658c6ff00fe1b6f010c672fd876bd8cae3224095e", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 6, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [10, 2, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED"] |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 383.3, "profit_loss": 17000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8dede4bd6c33d9db`／Learning State `5a6cc6676c50`</sub>
