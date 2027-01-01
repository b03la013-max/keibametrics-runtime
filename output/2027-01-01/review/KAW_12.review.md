# 2027-01-01 KAW_12 詳細反省（自動・実購入なし）

- 公式着順：3-5-7-6-2（上位3頭 [3, 5, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 4／3着 2；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 3010／損益 2310／PFS 430.0%
- 参照：{"revision": "KAW_12.r2", "ticket_sha256": "16fbc841b9ae1385fde7d25dc7b08780005788bb4218416781ff19e67543d464", "frozen_at": "2027-01-01T16:27:18.605092+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 17690／損益 11690／PFS 294.8%
- 参照：{"final_receipt_sha256": "1c0dc7438c7b43795574d3969b11b7a9e9655b65bb7670b262a035231e04377d", "result_receipt_sha256": "a49b17db130f71ad59c7080596703c5da5ee65a4cee77649c5519905c4c78709", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a1985d4eef0d86c6c7966927f1ef7d09af95d9285bb0c995979bffbc654d9d07", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 17690, "pfs": 147.4}, "effective_revision": "REVISION_1", "source_at": "2027-01-01T07:28:52.246631+00:00", "source_receipt_sha256": "0ecf740f19c081622e3fd2ae13dbb46c5016d36faa464577fc42fe6995c1bb5a", "signed_final_at": "2027-01-01T07:29:00.163114+00:00", "delivered_ticket_sha256": "df592fa1c31aa70863dda047975892a948f65d23cc89939c9e1d55797376368e", "settled_ticket_sha256": "1c0dc7438c7b43795574d3969b11b7a9e9655b65bb7670b262a035231e04377d", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.107} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 5, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 294.8, "profit_loss": 11690, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7340914aa38dbfa5`／Learning State `e0a36028bbaf`</sub>
