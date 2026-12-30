# 2026-12-30 OHI_08 詳細反省（自動・実購入なし）

- 公式着順：5-3-8-7-6（上位3頭 [5, 3, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 5／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_08.r2", "ticket_sha256": "128e1d36e5e2a6a6b6893a9f0ffd880f6ba8d7c28761f3313d4d5c75e03d984c", "frozen_at": "2026-12-30T14:22:20.658094+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 9210／損益 3210／PFS 153.5%
- 参照：{"final_receipt_sha256": "0e965ae8fc4ccc40645a517dab504cf03da5ee0fde376261bacf4580a88aa55a", "result_receipt_sha256": "cfd1b0ba37370ae2dddd1455ca2ee80f9154bed62eeef7b5526ad5c65424df96", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e3dec73e17d4e936e2c43d6115022f6c57d85df821885eb8bdbc56b2046eb3db", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 9210, "pfs": 76.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-30T05:30:12.547946+00:00", "source_receipt_sha256": "53c4a2100e79a1f64cc1950f174025f20abc0b6959fb687ecb988ba99329108e", "signed_final_at": "2026-12-30T05:30:23.091536+00:00", "delivered_ticket_sha256": "c040af439f0df85b88a23cc3e79f7d6971af807a7786e0d38ea07fe8c4623096", "settled_ticket_sha256": "0e965ae8fc4ccc40645a517dab504cf03da5ee0fde376261bacf4580a88aa55a", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [4]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 2, "SRI-L": 3, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.107} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ヨドギミ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 3, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 153.5, "profit_loss": 3210, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `848e3e984f24f75c`／Learning State `ae268dc13364`</sub>
