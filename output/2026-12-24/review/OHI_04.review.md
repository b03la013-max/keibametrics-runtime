# 2026-12-24 OHI_04 詳細反省（自動・実購入なし）

- 公式着順：2-6-7-5-4（上位3頭 [2, 6, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 150／損益 -550／PFS 21.4%
- 参照：{"revision": "OHI_04.r2", "ticket_sha256": "e5b472193bbb35529080571d9e49e47b7ac91bcd67f497a8c90b5c5bc0946ab0", "frozen_at": "2026-12-24T15:56:20.136563+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 5010／損益 2010／PFS 167.0%
- 参照：{"final_receipt_sha256": "0d4075f645865a10bef480b0633052eefead78a7d34c82fd2037f74d2ef8245c", "result_receipt_sha256": "fab8436c98794a769384c45c328add996a5032184efd578c7eb206f8e0fd3e94", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c33e49dc5a395caaf9d194a69d51b562fcead1bbeb006197b25e743397ddf926", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 4330, "pfs": 48.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T06:57:28.305745+00:00", "source_receipt_sha256": "74926116bb920b78925ca2dd1ff752c2c9058746d0c18beafb7d6133fcd1fed8", "signed_final_at": "2026-12-24T06:57:39.126344+00:00", "delivered_ticket_sha256": "7aade274387ad8c894bdac8489dad65024ea2daf5301f807ac957b3f9d5013d8", "settled_ticket_sha256": "0d4075f645865a10bef480b0633052eefead78a7d34c82fd2037f74d2ef8245c", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 6, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 167.0, "profit_loss": 2010, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `6c0216bd8af6cef8`／Learning State `6e90cdb94257`</sub>
